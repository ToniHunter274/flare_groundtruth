"""Ground truth for the flare-report task.

Runs every meter with whatever SciPy is installed, prints a JSON line, and
appends a Markdown row to $GITHUB_STEP_SUMMARY when it runs in GitHub Actions.
"""
import json, os, platform, sys

import numpy as np
import scipy
from scipy.integrate import simpson

METERS = {  # name: (P kPa abs, T degC, hourly readings, thousand m3/h at line conditions)
    "A": (152, 38, [15, 13, 15, 24, 30, 22, 12, 11, 11, 10, 10, 10, 11, 11, 11, 12, 12, 12, 14, 14, 15, 14, 15, 15]),
    "B": (214, 46, [11, 9, 9, 9, 11, 9, 11, 10, 12, 12, 15, 15, 15, 15, 15, 14, 15, 13, 12, 13, 13, 20, 34, 35]),
    "C": (131, 29, [16, 26, 19, 12, 13, 13, 14, 15, 16, 18, 24, 28, 24, 15, 14, 12, 12, 10, 11, 10, 9, 9, 9, 12]),
    "D": (118, 22, [14, 13, 13, 12, 12, 13, 14, 16, 19, 17, 15, 14, 13, 13, 14, 15, 16, 15, 14, 13, 13, 12, 12, 13, 14]),
    "E": (176, 41, [8, 9, 8, 10, 9, 11, 12, 11, 10, 9, 9, 10, 11, 12, 12, 11, 10, 10, 9, 9, 8, 8, 9, 9]),
    "F": (109, 17, [21, 20, 22, 21, 23, 22, 24, 23, 22, 21, 20, 21, 22, 23, 22, 21, 20, 20, 21, 22, 21, 20, 21]),
}


def main():
    label = sys.argv[1] if len(sys.argv) > 1 else "local"
    totals = {}
    for name, (p, t, q) in METERS.items():
        q_std = np.asarray(q, float) * (p / 101.325) * (288.15 / (t + 273.15))
        totals[name] = float(simpson(q_std, dx=1.0))
    result = {
        "label": label,
        "python": platform.python_version(),
        "scipy": scipy.__version__,
        "numpy": np.__version__,
        "totals": {k: round(v, 6) for k, v in totals.items()},
        "plant_total": round(sum(totals.values()), 6),
    }
    print(json.dumps(result))
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as fh:
            fh.write("| label | Python | SciPy | " + " | ".join(METERS) + " | plant |\n")
            fh.write("|" + "---|" * (len(METERS) + 4) + "\n")
            cells = [label, result["python"], result["scipy"]] + [f"{totals[k]:.3f}" for k in METERS]
            fh.write("| " + " | ".join(cells) + f" | {result['plant_total']:.3f} |\n")
    with open(f"result-{label}.json", "w") as fh:
        json.dump(result, fh, indent=1)


if __name__ == "__main__":
    main()
