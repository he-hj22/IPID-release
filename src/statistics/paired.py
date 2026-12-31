import numpy as np
from scipy.stats import t


def summary(rows):
    delta = np.array([r["reduction_pp"] for r in rows])
    radius = t.ppf(0.975, len(rows) - 1) * delta.std(ddof=1) / np.sqrt(len(rows))
    return dict(
        trials=len(rows),
        improved=int((delta > 0).sum()),
        B_pct=100 * np.mean([r["B"] / r["n"] for r in rows]),
        Jphi_pct=100 * np.mean([r["Jphi"] / r["n"] for r in rows]),
        reduction_pp=delta.mean(),
        lo95_pp=delta.mean() - radius,
        hi95_pp=delta.mean() + radius,
        saved=np.mean([r["saved"] for r in rows]),
    )
