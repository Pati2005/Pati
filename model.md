# Data and Models: Predicting the Heating Load of Buildings

## 1. Dataset

- **Name:** Energy Efficiency, UCI Machine Learning Repository
- **Source:** https://archive.ics.uci.edu/dataset/242/energy+efficiency
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Citation:** Tsanas, A. & Xifara, A. (2012). Energy Efficiency [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C51307
- **Contents:** 768 rows, each one a simulated building shape. There are 8 input features: relative compactness (X1), surface area (X2), wall area (X3), roof area (X4), overall height (X5), orientation (X6), glazing area (X7) and glazing area distribution (X8).
- **Target:** heating load Y1 (kWh/m^2). The cooling load Y2 is a second answer, so it is not used as an input.
- **Checks:** 0 missing values, 0 duplicate rows. The heating load ranges from 6.01 to 43.10 kWh/m^2, with a mean of 22.31 kWh/m^2.

## 2. Task

Supervised regression: predict the heating load from the 8 building features. The error is measured with the mean absolute error (MAE) in kWh/m^2.

## 3. Method

- The data are split into 614 training rows and 154 test rows (seed 42).
- For each model, the settings are chosen with 5-fold cross-validation on the training rows only.
- Each model is evaluated once on the test rows.
- Baseline: always predicting the training mean gives a test MAE of 9.272 kWh/m^2.

Models compared:

1. **Linear regression:** fits one straight-line (linear) formula of the 8 features.
2. **Decision tree:** splits the data with yes/no questions on the features; max_depth tried from {2, 4, 6, 8, 10, None}.
3. **Random forest:** averages 200 decision trees, each trained on a random sample of the rows; max_depth tried from {4, 6, 8, 10, None}.

## 4. Results

MAE in kWh/m^2:

| Model | Best setting | CV MAE (mean ± std) | Training MAE | Test MAE |
|---|---|---|---|---|
| Linear regression | none | 2.062 ± 0.095 | 2.041 | 2.182 |
| Decision tree | max_depth = 8 | 0.365 ± 0.026 | 0.162 | 0.404 |
| Random forest | max_depth = None | 0.344 ± 0.027 | 0.114 | 0.353 |

## 5. Interpretation

- All three models beat the 9.272 kWh/m^2 baseline.
- Both tree models are much better than linear regression. This shows that the heating load does not depend on the features in a simple straight-line way.
- Random forest is best on both the cross-validation MAE and the test MAE. Averaging many trees makes the predictions smoother than one tree.
- For each model, the test MAE is close to its cross-validation MAE, so the cross-validation estimates were reliable.

**Limitation:** the buildings are computer simulations made from only 12 basic shapes. Very similar buildings can appear in both the training and the test rows, so errors on real, new buildings may be larger.

## 6. Sources

1. Tsanas, A. & Xifara, A. (2012). Accurate quantitative estimation of energy performance of residential buildings using statistical machine learning tools. *Energy and Buildings*, 49, 560-567.
2. Breiman, L. (2001). Random forests. *Machine Learning*, 45, 5-32.
3. Pedregosa, F. et al. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, 12, 2825-2830.

## 7. AI-use statement

I used Claude (Anthropic) to help choose the dataset, write `code/compare_models.py` and draft the text of these pages. I used Gemini (Google) to help prepare my Week 10 slides. I ran all the code myself and checked that every number on the site comes from my scripts.

All numbers on this page are printed by `code/compare_models.py`.

[Back to home](index.md)
