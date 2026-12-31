import unittest
from argparse import Namespace
from importlib import import_module
from pathlib import Path
from experiments.runner import plan
from experiments.registry import INDEX


def jobs(target):
    return list(plan(Namespace(experiment=target, trace=None, data=Path("data/processed/mawi"),
                               trial=None, plan=True)))


class RegistryTest(unittest.TestCase):
    def test_jobs(self):
        self.assertEqual(list(INDEX), [f"E{i:02d}" for i in range(1, 22)])
        for row in INDEX.values():
            with self.subTest(experiment=row["id"]):
                self.assertTrue(callable(import_module(row["module"]).run))
                self.assertTrue(Path(row["document"]).is_file())
                self.assertTrue(Path(row["archive"]).is_file())

    def test_inputs(self):
        self.assertTrue(all(not c["trace"] for row, c, tr in jobs("core")))
        self.assertEqual(len(jobs("E04")), 3)
        self.assertEqual(sum(bool(c["trace"]) for row, c, tr in jobs("all")), 21)
        [(row, c, trials)] = jobs("E20")
        self.assertEqual(c["batches"], ["last"])
        self.assertEqual((c["confirmation_stream"], c["source_start"], len(trials)), (84,64,32))
        self.assertEqual(len(c["arms"]), 12)
