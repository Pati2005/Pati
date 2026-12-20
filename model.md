# Data and Models: Predicting the Heating Load of Buildings

## 1. Data card

- **Name:** Energy Efficiency, UCI Machine Learning Repository (I found and chose this dataset myself)
- **Source:** https://archive.ics.uci.edu/dataset/242/energy+efficiency
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Citation:** see reference [1]. The licence asks for credit to the creators, which this citation and link give.
- **What one row is:** one simulated residential building shape.
- **Size:** 768 rows, 8 input features.
- **Features:** relative compactness (X1), surface area (X2), wall area (X3), roof area (X4), overall height (X5), orientation (X6), glazing area (X7), glazing area distribution (X8).
- **Target:** heating load Y1 (kWh/m^2), from 6.01 to 43.10 kWh/m^2, mean 22.31 kWh/m^2.
- **Task:** supervised regression. The error metric is the mean absolute error (MAE) in kWh/m^2.

## 2. EDA decisions (one sentence each)

- There are 0 missing values, so no rows are removed or filled in.
- There are 0 duplicate rows, so no rows are dropped.
- The cooling load Y2 is a second answer, not something known in advance, so it is not used as an input.
- Orientation (X6) has only 4 distinct values and glazing area distribution (X8) only 6, and they are kept as numbers because tree models can split them directly.
- Relative compactness and surface area are almost perfectly correlated (correlation X1-X2: -0.992), so both are kept but their importances must be read together.
- Linear regression gets feature scaling inside its pipeline, while the tree models need no scaling.

## 3. Split rule and seed

Random 80/20 split: 614 training rows and 154 test rows, seed 42. All settings are chosen with 5-fold cross-validation (shuffled, seed 42) on the training rows only.

## 4. Models

Each model is a scikit-learn pipeline, tuned with a cross-validated grid search (GridSearchCV) on the same 5 folds:

1. **Dummy baseline:** always predicts the training mean.
2. **Linear regression:** StandardScaler + LinearRegression (no hyperparameters).
3. **Decision tree:** max_depth tried from {2, 4, 6, 8, 10, None}.
4. **Random forest:** 200 trees, max_depth tried from {4, 6, 8, 10, None}.

## 5. Results

Same split, same 5 folds, MAE in kWh/m^2:

| Model | Best setting | CV MAE (mean ± std) | Training MAE | Test MAE |
|---|---|---|---|---|
| Dummy (training mean) | none | 9.119 ± 0.274 | 9.105 | 9.272 |
| Linear regression | none | 2.062 ± 0.095 | 2.041 | 2.182 |
| Decision tree | max_depth = 8 | 0.365 ± 0.026 | 0.162 | 0.404 |
| Random forest | max_depth = None | 0.344 ± 0.027 | 0.114 | 0.353 |

**Chosen model: random forest**, because it has the lowest CV MAE. The model was chosen using CV results only, and the test rows were used once, after all choices.

All models beat the dummy. Both tree models are far better than linear regression, which shows that the heating load does not depend on the features in a straight-line way. For each model, the test MAE is close to its CV MAE.

## 6. Diagnostics for the random forest

### Learning curve

| Training rows | Training MAE | Validation MAE | Gap |
|---|---|---|---|
| 49 | 0.538 | 1.317 | 0.779 |
| 122 | 0.280 | 0.676 | 0.396 |
| 245 | 0.168 | 0.420 | 0.252 |
| 368 | 0.147 | 0.390 | 0.244 |
| 491 | 0.128 | 0.344 | 0.216 |

![Learning curve: training and validation MAE (kWh/m^2) against the number of training rows](learning_curve.png)

*Figure 1: training and validation MAE (kWh/m^2) against the number of training rows (count) for the random forest. The validation MAE keeps falling and stays above the training MAE, so the model is limited by variance.*

**Finding: limited by variance, not bias.** The training MAE is low (0.128 kWh/m^2), but the validation MAE is higher (0.344 kWh/m^2), a gap of 0.216 kWh/m^2. The validation MAE is still falling as rows are added, so more data would probably help.

### Residuals (test rows, true minus predicted)

Mean residual: -0.014 kWh/m^2, standard deviation 0.490 kWh/m^2, largest |residual| 1.286 kWh/m^2. The MAE is 0.198 kWh/m^2 for buildings with a predicted load below the median, and 0.507 kWh/m^2 above the median.

![Residuals (kWh/m^2) against predicted heating load (kWh/m^2) on the test rows](residuals.png)

*Figure 2: residuals (true minus predicted, kWh/m^2) against the predicted heating load (kWh/m^2) on the test rows. The residuals are centred on 0, and they spread wider for buildings with a high predicted load.*

**Finding:** the mean residual is close to 0, so the model does not over- or under-predict on average. The errors are larger for buildings with a high heating load.

### Permutation importance (test rows)

Increase in test MAE (kWh/m^2) when one feature is shuffled:

| Feature | Increase in MAE |
|---|---|
| X1 relative compactness | 4.245 ± 0.269 |
| X7 glazing area | 2.448 ± 0.148 |
| X2 surface area | 2.132 ± 0.119 |
| X5 overall height | 1.580 ± 0.125 |
| X4 roof area | 1.333 ± 0.108 |
| X3 wall area | 1.220 ± 0.128 |
| X8 glazing area distribution | 0.300 ± 0.026 |
| X6 orientation | 0.007 ± 0.014 |

**Finding:** relative compactness matters most (4.245 kWh/m^2). Orientation has almost no effect (0.007 kWh/m^2). Because X1 and X2 are so strongly correlated, their importances partly share the same information.

## 7. Limitation

The buildings are computer simulations made from a small set of basic shapes, so very similar buildings can be in both the training and the test rows. Errors on real, new buildings may be larger.

## 8. References (IEEE style)

[1] A. Tsanas and A. Xifara, "Energy Efficiency," UCI Machine Learning Repository, 2012. [Online]. Available: https://doi.org/10.24432/C51307

[2] A. Tsanas and A. Xifara, "Accurate quantitative estimation of energy performance of residential buildings using statistical machine learning tools," *Energy and Buildings*, vol. 49, pp. 560-567, 2012.

[3] L. Breiman, "Random forests," *Machine Learning*, vol. 45, no. 1, pp. 5-32, 2001.

[4] F. Pedregosa et al., "Scikit-learn: Machine learning in Python," *J. Mach. Learn. Res.*, vol. 12, pp. 2825-2830, 2011.

## 9. AI-use statement

I used Claude (Anthropic) to help choose the dataset, write `code/compare_models.py` and draft the text of these pages. I used Gemini (Google) to help prepare my Week 10 slides. I ran all the code myself and checked that every number on the site comes from my scripts.

All numbers and figures on this page are produced by `code/compare_models.py`.

[Back to home](index.md)
