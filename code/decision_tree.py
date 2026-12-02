import io, platform, urllib.request, zipfile
import numpy as np, pandas as pd, sklearn
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import KFold, cross_val_score, train_test_split
from sklearn.tree import DecisionTreeRegressor

url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00294/CCPP.zip"
with zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(url).read())) as z:
    with z.open("CCPP/Folds5x2_pp.xlsx") as f:
        df = pd.read_excel(f)
X, y = df[["AT", "V", "AP", "RH"]], df["PE"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

cv = KFold(n_splits=5, shuffle=True, random_state=42)
for d in [2, 4, 6, 8, 10, None]:
    m = DecisionTreeRegressor(max_depth=d, random_state=42)
    s = -cross_val_score(m, X_train, y_train, cv=cv, scoring="neg_mean_absolute_error")
    print(f"max_depth={d} -> CV MAE = {s.mean():.3f} ± {s.std():.3f} MW")

tree = DecisionTreeRegressor(max_depth=10, random_state=42).fit(X_train, y_train)
print(f"Baseline — test: {mean_absolute_error(y_test, [y_train.mean()]*len(y_test)):.2f} MW")
print(f"Your method — training: {mean_absolute_error(y_train, tree.predict(X_train)):.2f} MW")
print(f"Your method — test, evaluated once: {mean_absolute_error(y_test, tree.predict(X_test)):.2f} MW")
print(f"Python {platform.python_version()}, NumPy {np.__version__}, pandas {pd.__version__}, scikit-learn {sklearn.__version__}")
