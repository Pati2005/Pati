# Code

Every number on this site is printed by one of these scripts.

| Script | What it does | Run command |
|---|---|---|
| [code/numerical.py](https://github.com/Pati2005/Pati/blob/main/code/numerical.py) | RC charging circuit: Euler, RK4 and the exact solution; saves `rc_charging.png` | `python code/numerical.py` |
| [code/compare_models.py](https://github.com/Pati2005/Pati/blob/main/code/compare_models.py) | Downloads the Energy Efficiency data, compares the dummy baseline and three models, and saves `learning_curve.png` and `residuals.png` | `python code/compare_models.py` |

## How to reproduce

```
git clone https://github.com/Pati2005/Pati.git
cd Pati
pip install -r requirements.txt
python code/numerical.py
python code/compare_models.py
```

Versions used: Python 3.13.18, NumPy 2.5.5, pandas 3.1.2, scikit-learn 1.9.1, Matplotlib 3.11.2. The seed is fixed at 42, so every run prints the same numbers.

[Back to home](index.md)
