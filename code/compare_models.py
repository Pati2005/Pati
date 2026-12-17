"""Compare three regression models on the UCI Energy Efficiency dataset.

Source:  https://archive.ics.uci.edu/dataset/242/energy+efficiency
Licence: CC BY 4.0
Target:  Y1 = heating load of a building (kWh/m^2)
Run:     python code/compare_models.py
"""
import platform
import numpy as np
import pandas as pd
import sklearn
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import GridSearchCV, KFold, train_test_split
from sklearn.tree import DecisionTreeRegressor

SEED = 42
UNIT = "kWh/m^2"
URL = "https://archive.ics.uci.edu/static/public/242/data.csv"
FEATURES = ["X1", "X2", "X3", "X4", "X5", "X6", "X7", "X8"]
TARGET = "Y1"

# 1. Load the data. Y2 (cooling load) is a second answer, so it is NOT an input.
df = pd.read_csv(URL)[FEATURES + [TARGET]]
print(f"Rows: {len(df)}, input features: {len(FEATURES)}")
print(f"Missing values: {df.isna().sum().sum()}, duplicate rows: {df.duplicated().sum()}")
print(f"Heating load: min={df[TARGET].min():.2f}, max={df[TARGET].max():.2f}, "
      f"mean={df[TARGET].mean():.2f} {UNIT}")

# 2. Keep 20% of the rows hidden for the final test.
X_train, X_test, y_train, y_test = train_test_split(
    df[FEATURES], df[TARGET], test_size=0.2, random_state=SEED)
print(f"Training rows: {len(X_train)}, test rows: {len(X_test)}, seed: {SEED}")

# 3. The models, and the settings to try for each one.
models = {
    "Linear regression": (LinearRegression(), {}),
    "Decision tree": (DecisionTreeRegressor(random_state=SEED),
                      {"max_depth": [2, 4, 6, 8, 10, None]}),
    "Random forest": (RandomForestRegressor(n_estimators=200, random_state=SEED),
                      {"max_depth": [4, 6, 8, 10, None]}),
}

# 4. Choose settings with 5-fold cross-validation on the training rows only,
#    then use the test rows once per model.
cv = KFold(n_splits=5, shuffle=True, random_state=SEED)
baseline = mean_absolute_error(y_test, np.full(len(y_test), y_train.mean()))
print(f"\nBaseline (always predict the training mean): test MAE = {baseline:.3f} {UNIT}")
print(f"\nMAE in {UNIT}")
print("Model | best setting | CV MAE (mean ± std) | training MAE | test MAE")
for name, (model, grid) in models.items():
    search = GridSearchCV(model, grid, cv=cv, scoring="neg_mean_absolute_error")
    search.fit(X_train, y_train)
    i = search.best_index_
    cv_mean = -search.cv_results_["mean_test_score"][i]
    cv_std = search.cv_results_["std_test_score"][i]
    setting = ", ".join(f"{k}={v}" for k, v in search.best_params_.items()) or "none"
    train_mae = mean_absolute_error(y_train, search.predict(X_train))
    test_mae = mean_absolute_error(y_test, search.predict(X_test))
    print(f"{name} | {setting} | {cv_mean:.3f} ± {cv_std:.3f} | {train_mae:.3f} | {test_mae:.3f}")

print(f"\nPython {platform.python_version()}, NumPy {np.__version__}, "
      f"pandas {pd.__version__}, scikit-learn {sklearn.__version__}")
