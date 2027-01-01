"""Day 3. What TrustyAI calculates, written by hand, so that the numbers mean something to you.

Run: python monitor.py
"""
import numpy as np
from scipy import stats

from buns import COLUMNS, make_data


def weights_gb(billion_parameters: float, bits: int) -> float:
    """GPU memory for the weights only. The KV cache comes on top."""
    # >>> Return the size in GB: parameters times bytes per parameter. (8 bits are one byte.)
    return billion_parameters * bits / 8
    # <<<


def favourable_rate(outcomes) -> float:
    return float(np.mean(np.asarray(outcomes) == 1))


def spd(unprivileged, privileged) -> float:
    """Statistical parity difference. 0 is even; outside -0.1 to 0.1 is a warning."""
    # >>> Return the unprivileged group's favourable rate minus the privileged group's.
    return favourable_rate(unprivileged) - favourable_rate(privileged)
    # <<<


def dir_(unprivileged, privileged) -> float:
    """Disparate impact ratio. 1 is even; below 0.8 or above 1.2 is a warning."""
    # >>> Return the unprivileged group's favourable rate divided by the privileged group's.
    return favourable_rate(unprivileged) / favourable_rate(privileged)
    # <<<


def drift_p_value(training_column, live_column) -> float:
    """Mean shift: how likely is a difference this big if both come from the same distribution?"""
    # >>> Return the p-value of a two-sample t-test that does not assume equal variances (scipy.stats.ttest_ind).
    return float(stats.ttest_ind(training_column, live_column, equal_var=False).pvalue)
    # <<<


if __name__ == "__main__":
    for bits in (16, 8, 4):
        print(f"8 billion parameters at {bits} bits: {weights_gb(8, bits):.0f} GB, before the KV cache")
    # Who did the course model say yes to? 1 is yes.
    stockholm, gothenburg = [1] * 50 + [0] * 50, [1] * 30 + [0] * 70
    print(f"Gothenburg compared with Stockholm: SPD {spd(gothenburg, stockholm):.2f}, DIR {dir_(gothenburg, stockholm):.2f}")
    july, _ = make_data("july")
    for month in ("july", "january"):
        live, _ = make_data(month, seed=2)
        for i, name in enumerate(COLUMNS):
            p = drift_p_value(july[:, i], live[:, i])
            print(f"{month:8} {name:17} p = {p:.3g} {'DRIFT' if p < 0.05 else 'ok'}")
