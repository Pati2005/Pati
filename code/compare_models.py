"""Compare regression models on the UCI Energy Efficiency dataset.

Source:  https://archive.ics.uci.edu/dataset/242/energy+efficiency
Licence: CC BY 4.0
Target:  Y1 = heating load of a building (kWh/m^2)
Run:     python code/compare_models.py
Output:  printed numbers, learning_curve.png and residuals.png
"""
import platform
import numpy as np
import pandas as pd
import sklearn
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import GridSearchCV, KFold, learning_curve, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeRegressor

SEED = 42
UNIT = "kWh/m^2"
URL = "https://archive.ics.uci.edu/static/public/242/data.csv"
FEATURES = ["X1", "X2", "X3", "X4", "X5", "X6", "X7", "X8"]
NAMES = {"X1": "relative compactness", "X2": "surface area", "X3": "wall area",
         "X4": "roof area", "X5": "overall height", "X6": "orientation",
         "X7": "glazing area", "X8": "glazing area distribution"}
TARGET = "Y1"

# ---------- 1. Data and EDA ----------
df = pd.read_csv(URL)[FEATURES + [TARGET]]  # Y2 (cooling load) is a second answer, not an input
print("=== Data ===")
print(f"Rows: {len(df)}, input features: {len(FEATURES)}")
print(f"Missing values: {df.isna().sum().sum()}, duplicate rows: {df.duplicated().sum()}")
print(f"Heating load: min={df[TARGET].min():.2f}, max={df[TARGET].max():.2f}, "
      f"mean={df[TARGET].mean():.2f} {UNIT}")
print("Distinct values per feature: " +
      ", ".join(f"{c}={df[c].nunique()}" for c in FEATURES))
print(f"Correlation X1-X2: {df['X1'].corr(df['X2']):.3f}")
print("Correlation with heating load: " +
      ", ".join(f"{c}={df[c].corr(df[TARGET]):.3f}" for c in FEATURES))

# ---------- 2. Split ----------
X_train, X_test, y_train, y_test = train_test_split(
    df[FEATURES], df[TARGET], test_size=0.2, random_state=SEED)
print(f"\nSplit: random 80/20, training rows: {len(X_train)}, test rows: {len(X_test)}, seed: {SEED}")

# ---------- 3. Models: each one is a pipeline with a cross-validated search ----------
models = {
    "Dummy (training mean)": (Pipeline([("model", DummyRegressor(strategy="mean"))]), {}),
    "Linear regression": (Pipeline([("scale", StandardScaler()),
                                    ("model", LinearRegression())]), {}),
    "Decision tree": (Pipeline([("model", DecisionTreeRegressor(random_state=SEED))]),
                      {"model__max_depth": [2, 4, 6, 8, 10, None]}),
    "Random forest": (Pipeline([("model", RandomForestRegressor(n_estimators=200,
                                                                random_state=SEED))]),
                      {"model__max_depth": [4, 6, 8, 10, None]}),
}
cv = KFold(n_splits=5, shuffle=True, random_state=SEED)
fitted, rows = {}, []
for name, (pipe, grid) in models.items():
    search = GridSearchCV(pipe, grid, cv=cv, scoring="neg_mean_absolute_error")
    search.fit(X_train, y_train)
    i = search.best_index_
    setting = ", ".join(f"{k.replace('model__', '')}={v}"
                        for k, v in search.best_params_.items()) or "none"
    fitted[name] = search.best_estimator_
    rows.append([name, setting, -search.cv_results_["mean_test_score"][i],
                 search.cv_results_["std_test_score"][i]])

# Choose the model by CV error only; the test set has not been used yet.
chosen = min(rows[1:], key=lambda r: r[2])[0]

# ---------- 4. Test set, used once after all choices ----------
print(f"\n=== Results (same split, same 5 folds, MAE in {UNIT}) ===")
print("Model | best setting | CV MAE (mean ± std) | training MAE | test MAE")
for name, setting, cv_mean, cv_std in rows:
    m = fitted[name]
    train_mae = mean_absolute_error(y_train, m.predict(X_train))
    test_mae = mean_absolute_error(y_test, m.predict(X_test))
    print(f"{name} | {setting} | {cv_mean:.3f} ± {cv_std:.3f} | {train_mae:.3f} | {test_mae:.3f}")
print(f"Chosen model (lowest CV MAE): {chosen}")
best = fitted[chosen]

# ---------- 5. Learning curve (training rows only) ----------
sizes, tr, va = learning_curve(best, X_train, y_train, cv=cv,
                               train_sizes=[0.1, 0.25, 0.5, 0.75, 1.0],
                               scoring="neg_mean_absolute_error")
tr, va = -tr.mean(axis=1), -va.mean(axis=1)
print(f"\n=== Learning curve: {chosen} (MAE in {UNIT}) ===")
print("training rows | training MAE | validation MAE | gap")
for n, a, b in zip(sizes, tr, va):
    print(f"{n} | {a:.3f} | {b:.3f} | {b - a:.3f}")
plt.figure()
plt.plot(sizes, tr, "o-", label="Training MAE")
plt.plot(sizes, va, "s-", label="Validation MAE (5-fold CV)")
plt.xlabel("Number of training rows (count)")
plt.ylabel(f"Mean absolute error ({UNIT})")
plt.title(f"Learning curve: {chosen}")
plt.legend(); plt.grid(True)
plt.savefig("learning_curve.png", dpi=150, bbox_inches="tight")

# ---------- 6. Residuals on the test set ----------
pred = best.predict(X_test)
res = y_test.values - pred
print(f"\n=== Residuals on test rows: {chosen} (true - predicted, {UNIT}) ===")
print(f"Mean residual: {res.mean():.3f}, std: {res.std():.3f}, "
      f"largest |residual|: {np.abs(res).max():.3f}")
low = pred < np.median(pred)
print(f"MAE for predicted load below median: {np.abs(res[low]).mean():.3f}, "
      f"above median: {np.abs(res[~low]).mean():.3f}")
plt.figure()
plt.scatter(pred, res, s=15)
plt.axhline(0, color="black", lw=1)
plt.xlabel(f"Predicted heating load ({UNIT})")
plt.ylabel(f"Residual: true - predicted ({UNIT})")
plt.title(f"Residuals on test rows: {chosen}")
plt.grid(True)
plt.savefig("residuals.png", dpi=150, bbox_inches="tight")

# ---------- 7. Permutation importance on the test set ----------
imp = permutation_importance(best, X_test, y_test, n_repeats=10, random_state=SEED,
                             scoring="neg_mean_absolute_error")
print(f"\n=== Permutation importance: {chosen} "
      f"(increase in test MAE when a feature is shuffled, {UNIT}) ===")
for j in np.argsort(-imp.importances_mean):
    print(f"{FEATURES[j]} ({NAMES[FEATURES[j]]}): "
          f"{imp.importances_mean[j]:.3f} ± {imp.importances_std[j]:.3f}")

print(f"\nPython {platform.python_version()}, NumPy {np.__version__}, pandas {pd.__version__}, "
      f"scikit-learn {sklearn.__version__}, Matplotlib {matplotlib.__version__}")
