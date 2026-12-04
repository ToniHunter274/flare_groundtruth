# Flare ground truth

| run | Python | SciPy | NumPy | A | B | C | D | E | F | plant |
|---|---|---|---|---|---|---|---|---|---|---|
| fresh-py3.11 | 3.11.18 | 1.17.1 | 2.4.6 | 448.839 | 612.582 | 427.325 | 379.741 | 361.264 | 502.828 | 2732.579 |
| fresh-py3.12 | 3.12.16 | 1.18.1 | 2.5.5 | 448.839 | 612.582 | 427.325 | 379.741 | 361.264 | 502.828 | 2732.579 |
| fresh-py3.8 | 3.8.20 | 1.10.1 | 1.24.4 | 449.881 | 617.349 | 428.558 | 379.741 | 359.405 | 502.828 | 2737.762 |
| fresh-py3.9 | 3.9.25 | 1.13.1 | 2.0.2 | 448.839 | 612.582 | 427.325 | 379.741 | 361.264 | 502.828 | 2732.579 |
| may2023-py3.11 | 3.11.18 | 1.10.1 | 1.24.3 | 449.881 | 617.349 | 428.558 | 379.741 | 359.405 | 502.828 | 2737.762 |
| may2023-py3.9 | 3.9.25 | 1.10.1 | 1.24.3 | 449.881 | 617.349 | 428.558 | 379.741 | 359.405 | 502.828 | 2737.762 |

## Docker cache demo (second build, no flags)

```
Second build, pip step:
22:#6 [2/4] RUN pip install numpy scipy
23-#6 CACHED
Lines marked CACHED:
1
```


## pip no-upgrade demo (existing virtualenv)

```
Before:
scipy 1.10.1
pip install numpy scipy (no --upgrade):
Requirement already satisfied: numpy in /tmp/venvB/lib/python3.11/site-packages (1.24.3)
Requirement already satisfied: scipy in /tmp/venvB/lib/python3.11/site-packages (1.10.1)

[notice] A new release of pip is available: 24.0 -> 26.3
[notice] To update, run: python -m pip install --upgrade pip
After:
scipy 1.10.1
{"label": "stale-venv-B-after-pip-install", "python": "3.11.18", "scipy": "1.10.1", "numpy": "1.24.3", "totals": {"A": 449.880681, "B": 617.348949, "C": 428.558045, "D": 379.741182, "E": 359.405422, "F": 502.827911}, "plant_total": 2737.762191}
```
