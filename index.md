# Term Project: RC Charging Circuit and Heating-Load Prediction

**Patrycja Kowalewska**, İzmir Kâtip Çelebi University, Department of Electronics and Telecommunications

## Abstract 1: Numerical problem

This part simulates a series RC circuit (V_s = 5 V, R = 1000 ohm, C = 0.001 F) charging from 0 V. The voltage across the capacitor is computed up to t = 1.0 s with two methods, Forward Euler and classical RK4, and compared with the exact solution. At step size h = 0.2 s, the Euler error is 2.01e-01 V and the RK4 error is 2.90e-05 V. Halving the step size confirms that Euler is a first-order method (order 1.02) and RK4 is a fourth-order method (order 4.03).

## Abstract 2: Model comparison

This part predicts the heating load of a building (kWh/m^2) from 8 design features, using the UCI Energy Efficiency dataset (768 rows, CC BY 4.0). Three models are compared: linear regression, decision tree and random forest. Settings are chosen with 5-fold cross-validation on 614 training rows, and each model is tested once on 154 hidden test rows (seed 42). Random forest has the lowest test MAE (0.353 kWh/m^2), then the decision tree (0.404 kWh/m^2) and linear regression (2.182 kWh/m^2). Always predicting the training mean gives a test MAE of 9.272 kWh/m^2.

## Pages

- [Numerical problem](numerical.md)
- [Data and models](model.md)
- [Presentation](presentation.md)
- [Code](code.md)
