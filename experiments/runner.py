"""Sequential experiment execution. Analysis and publishing use separate tools."""
import argparse
from datetime import datetime, timezone
from importlib import import_module
import json
from pathlib import Path
import platform
from tempfile import mkdtemp

import yaml

from .registry import config, select


def now():
    return datetime.now(timezone.utc)


def plan(args):
    rows = select(args.experiment)
    if not rows:
        raise ValueError("unknown experiment or group")
    if args.trace and len(rows) != 1:
        raise ValueError("--trace selects a single experiment")
    dates = [Path(name).name.split(".")[0] for name in config(select("E04")[0])["archives"]]
    for row in rows:
        c = config(row)
        count = c["synthetic_trials"] if row["repetitions"] == "synthetic_trials" else 1
        if args.trace and row["trace"] == "none":
            raise ValueError(f"{row['id']} does not accept a trace")
        paths = []
        if row["trace"] != "required" and not args.trace:
            paths.append(None)
        if args.trace:
            paths.append(args.trace)
        elif row["trace"] == "required" or (row["trace"] == "optional" and args.experiment == "all"):
            paths += [args.data / (str(name) + ".npz") for name in c.get("trace_dates", dates)]
        for trace in paths:
            if trace and not args.plan and not trace.is_file():
                raise ValueError(f"missing {trace}, see reproduction/datasets.md")
            n = 1 if trace else count
            if args.trial is not None and not 0 <= args.trial < n:
                raise ValueError(f"{row['id']} accepts trial 0..{n-1} for this input")
            yield row, dict(c, trace=str(trace.resolve()) if trace else None), (
                range(n) if args.trial is None else [args.trial])


def execute(row, c, trials):
    parent = Path("runs") / row["module"].split(".")[2]
    parent.mkdir(parents=True, exist_ok=True)
    out = Path(mkdtemp(prefix=now().strftime("%Y%m%dT%H%M%SZ-"), dir=parent))
    print(out, flush=True)
    (out / "config.yaml").write_text(yaml.safe_dump(c))
    state = dict(experiment=row["id"], release="1.1.0", python=platform.python_version(),
                 start=now().isoformat(), trials=list(trials), completed=[], status="running")
    log = out / "metadata.json"
    log.write_text(json.dumps(state, indent=2))
    try:
        run = import_module(row["module"]).run
        for i in trials:
            target = out / f"trial-{i:02d}"
            target.mkdir()
            run(c.copy(), i, target)
            state["completed"].append(i)
            log.write_text(json.dumps(state, indent=2))
        state["status"] = "finished"
    except BaseException as exc:
        state.update(status="interrupted", reason=type(exc).__name__)
        raise
    finally:
        state["end"] = now().isoformat()
        log.write_text(json.dumps(state, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiment")
    parser.add_argument("--trial", type=int)
    parser.add_argument("--trace", type=Path)
    parser.add_argument("--data", type=Path, default=Path("data/processed/mawi"))
    parser.add_argument("--plan", action="store_true", help="list inputs without executing")
    args = parser.parse_args()
    try:
        jobs = list(plan(args))
    except ValueError as error:
        parser.error(str(error))
    for row, c, trials in jobs:
        if args.plan:
            print(row["id"], row["title"], len(trials), c["trace"] or "synthetic")
        else:
            execute(row, c, trials)
