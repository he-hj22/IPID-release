from src.traffic.engine import write
from src.traffic.synthetic import records


def run(config, trial, out):
    conditions = ((mode,"single") for mode in config["exp3a_arrival_modes"])
    write(out / "records.jsonl", records(config, trial, conditions))
