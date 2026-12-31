"""Compare time compression and destination skew on a shared original path."""
import argparse
import csv
from pathlib import Path
from tempfile import mkdtemp

import yaml
from experiments.allocation import CONFIG, build, path


def main():
    c = yaml.safe_load(CONFIG.read_bytes())
    c.update(yaml.safe_load(Path("configs/prediction.yaml").read_bytes()))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trial", type=int, choices=range(c["synthetic_trials"]), default=0)
    i = parser.parse_args().trial
    baseline = build()
    Path("runs").mkdir(exist_ok=True)
    out = Path(mkdtemp(dir="runs", prefix="traffic-"))
    (out / "config.yaml").write_text(yaml.safe_dump(c))
    print(out)
    with (out / "traffic.csv").open("x", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["trial", "seed", "mode", "destinations", "n", "collisions", "conflict"])
        for mode in ("poisson", "onoff_heavy_long"):
            for dist in ("uniform", "zipf"):
                times, keys, seed = path(c, i, burst=mode != "poisson", uniform=dist == "uniform")
                count, = baseline(times, keys, seed, c["per_bucket_main_r"],
                                  c["destinations"], c["baseline_ticks_per_time"], True)
                writer.writerow([i, seed, mode, dist, len(times), count, count / len(times)])
                print(mode, dist, count, len(times))
                del times, keys


if __name__ == "__main__":
    main()
