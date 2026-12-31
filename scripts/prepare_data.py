"""Convert registered local MAWI .dump.gz archives to compact, anonymous NPZ files."""

import argparse
import gzip
import hashlib
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.workloads.pcap import frames


class DigestReader:
    """Identify the archived input during the same pass as decompression."""

    def __init__(self, raw):
        self.raw = raw
        self.digest = hashlib.sha256()

    def read(self, n=-1):
        chunk = self.raw.read(n)
        self.digest.update(chunk)
        return chunk


def decode(path, config, audit):
    ipv4 = df = total = 0
    records = []
    anomalies = {}
    with path.open("rb") as raw:
        archive = DigestReader(raw)
        with gzip.GzipFile(fileobj=archive) as stream:
            for t, b in frames(stream, anomalies=anomalies):
                total += 1
                if len(b) < 34 or b[12:14] != b"\x08\x00" or b[14] >> 4 != 4:
                    continue
                h = (b[14] & 15) * 4
                if h < 20 or len(b) < 14 + h or int.from_bytes(b[16:18], "big") < h:
                    continue
                ipv4 += 1
                bits = int.from_bytes(b[20:22], "big")
                df += bool(bits & 16384)
                if bits or b[23] not in config["protocols"]:
                    continue
                records.append(
                    (
                        t,
                        int.from_bytes(b[26:30], "big"),
                        int.from_bytes(b[30:34], "big"),
                        b[23],
                        total in anomalies,
                    )
                )
    if archive.digest.hexdigest() != config["archives"][path.name]:
        raise ValueError(f"unexpected MAWI archive content for {path.name}")
    if not records:
        raise ValueError("no eligible records")
    if audit is not None:
        audit.update(
            length_mismatches=len(anomalies),
            larger_than_original=sum(
                size > original for size, original, _ in anomalies.values()
            ),
            larger_than_snaplen=sum(
                size > snap for size, _, snap in anomalies.values()
            ),
            maximum_mismatched_record=max(
                (a[0] for a in anomalies.values()), default=0
            ),
        )
    return np.asarray(records, dtype="i8"), {
        "frames": total,
        "ipv4": ipv4,
        "df_share": df / ipv4,
        "eligible": len(records),
        "eligible_share": len(records) / ipv4,
    }


def clean(path, out, config):
    if path.name not in config["archives"]:
        raise ValueError(f"unregistered date: {path.name}")
    name = path.name.split(".")[0]
    audit = {}
    data, stats = decode(path, config, audit)
    sources, counts = np.unique(data[:, 1], return_counts=True)
    keep = sources[np.argsort(-counts, kind="stable")[: config["source_count"]]]
    selected = data[np.isin(data[:, 1], keep)]
    start = datetime.strptime(name, "%Y%m%d%H%M").replace(
        tzinfo=timezone(timedelta(hours=9))
    )
    span = config["span_s"]
    selected[:, 0] -= int(start.timestamp()) * 10**6
    inside = (selected[:, 0] >= 0) & (selected[:, 0] < span * 1_000_000)
    selected = selected[inside]
    n = len(selected)
    if n < config["mawi_min_packets"]:
        raise ValueError(f"{name} only has {n} selected packets")
    inversions = int((np.diff(selected[:, 0]) < 0).sum())
    if audit is not None:
        valid = data[data[:, 4] == 0]
        src2, cnt2 = np.unique(valid[:, 1], return_counts=True)
        alternate = src2[np.argsort(-cnt2, kind="stable")[: len(keep)]]
        audit.update(
            eligible_mismatch=int(data[:, 4].sum()),
            same_top_sources=bool(np.array_equal(np.sort(keep), np.sort(alternate))),
            selected_mismatch=int(selected[:, 4].sum()),
        )
    t, src, dst, proto = selected[np.argsort(selected[:, 0], kind="stable"), :4].T
    src = np.unique(src, return_inverse=True)[1].astype("u4")
    dest, idx, counts = np.unique(dst, return_counts=True, return_inverse=True)
    probs = counts / n
    gaps = np.diff(t)
    stats.update(
        start=start.isoformat(),
        end=(start + timedelta(seconds=span)).isoformat(),
        selected=n,
        sources=len(keep),
        udp=int((proto == 17).sum()),
        icmp=int((proto == 1).sum()),
        M=len(dest),
        pps=n / span,
        lambda_security=n / span * config["trace_security_dt"],
        lambda_reasm=n / span * config["trace_t_reasm"],
        cv=gaps.std() / gaps.mean(),
        top_share=probs.max(),
        entropy_bits=-sum(probs * np.log2(probs)),
        inversions=inversions,
        ties=(gaps == 0).sum(),
        outside=int((~inside).sum()),
    )
    path = out / (name + ".npz")
    if not path.exists():
        with path.open("xb") as f:
            np.savez_compressed(
                f, time_us=t, src=src, dst=idx.astype("u4"), proto=proto.astype("u1")
            )
    else:
        with np.load(path) as old:
            for k, v in zip(["time_us", "src", "dst", "proto"], [t, src, idx, proto]):
                if not np.array_equal(v, old[k]):
                    raise ValueError("existing cache mismatch")
    return dict(name=name, **audit, **stats)




def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archives", type=Path, nargs="+")
    parser.add_argument("--out", type=Path, default=ROOT / "data/processed/mawi")
    args = parser.parse_args()
    config = yaml.safe_load((ROOT / "configs/datasets.yaml").read_bytes())
    config.update(yaml.safe_load((ROOT / "configs/metrics.yaml").read_bytes()))
    config.update(yaml.safe_load((ROOT / "configs/traffic/E04.yaml").read_bytes()))
    args.out.mkdir(parents=True, exist_ok=True)
    for archive in args.archives:
        print(json.dumps(clean(archive, args.out, config), default=lambda x: x.item()))


if __name__ == "__main__":
    main()
