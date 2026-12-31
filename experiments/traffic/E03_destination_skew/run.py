from src.traffic.engine import write
from src.traffic.synthetic import records


def run(config, trial, out):
    conditions = ((mode,dist) for mode in ("poisson",config["exp3b_heavy_burst_mode"]) for dist in config["exp3b_dest_distributions"])
    write(out / "records.jsonl", records(config, trial, conditions))
