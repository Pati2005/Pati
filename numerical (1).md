# Numerical Problem: RC Charging Circuit

## 1. Model, assumptions and governing equation

A series DC RC charging circuit with V_s = 5 V, R = 1000 ohm and C = 0.001 F. Initial condition: V_C(0) = 0 V. Assumptions: ideal lumped elements, constant R and C, and zero source resistance.

Unknown: the capacitor voltage V_C(t) (V), for time t (s) from 0 s to 1.0 s.

Governing equation: dV_C/dt = (V_s - V_C) / (R C).

**Question:** what is the capacitor voltage V_C at t = 1.0 s, and how accurately do Forward Euler and RK4 compute it?

## 2. Derivation

From Kirchhoff's voltage law, V_s = I R + V_C, and the capacitor current is I = C dV_C/dt. Together these give the ODE

dV_C/dt = g(t, V_C) = (V_s - V_C) / (R C) = 5 - V_C (V/s).

Derivative by hand: dg/dV_C = -1/(R C) = -1.0 s^-1. The time constant is tau = R C = 1.0 s, so t = 1.0 s is exactly one time constant.

Update equations for one step of size h:

- Forward Euler: V_(n+1) = V_n + h g(V_n)
- RK4: k1 = g(V_n), k2 = g(V_n + h k1/2), k3 = g(V_n + h k2/2), k4 = g(V_n + h k3), then V_(n+1) = V_n + (h/6)(k1 + 2 k2 + 2 k3 + k4)

## 3. Method

Forward Euler and classical fourth-order Runge-Kutta (RK4), from t = 0 s to t = 1.0 s, with step size h = 0.2 s, then halved to 0.1 s, 0.05 s and 0.025 s. Start value: V_C(0) = 0 V.

**Convergence criterion:** h is halved until the ratio between successive errors settles near the value expected from each method's order (about 2 for Euler and about 16 for RK4). Both methods are also checked against the exact solution V_C(t) = V_s (1 - exp(-t / (R C))).

## 4. Results

Exact value: V_C(1.0 s) = 3.160603 V.

| h (s) | Euler V_C(1.0 s) (V) | Euler error (V) | RK4 V_C(1.0 s) (V) | RK4 error (V) |
|---|---|---|---|---|
| 0.200 | 3.361600 | 2.01e-01 | 3.160574 | 2.90e-05 |
| 0.100 | 3.256608 | 9.60e-02 | 3.160601 | 1.67e-06 |
| 0.050 | 3.207570 | 4.70e-02 | 3.160603 | 9.99e-08 |
| 0.025 | 3.183838 | 2.32e-02 | 3.160603 | 6.11e-09 |

![Capacitor voltage V_C (V) against time t (s) for the exact solution, Forward Euler and RK4 with h = 0.2 s](rc_charging.png)

*Figure: capacitor voltage V_C (V) against time t (s). Forward Euler with h = 0.2 s ends above the exact curve, while RK4 lies on top of it.*

## 5. Verification

When h is halved, the Euler error shrinks by a ratio of 2.09, 2.04 and 2.02 (order 1.02), and the RK4 error by 17.4, 16.7 and 16.3 (order 4.03). These match the expected orders of 1 and 4, which confirms that both methods are implemented correctly.

**Independent check:** the exact solution gives V_C(1.0 s) = 3.160603 V. RK4 with h = 0.2 s agrees with it to within 2.90e-05 V, and with h = 0.025 s to within 6.11e-09 V.

## 6. Interpretation

**Physical meaning:** after one time constant (t = 1.0 s), the capacitor has charged from 0 V to 3.160603 V, part of the way towards the 5 V source. RK4 reaches an error of 2.90e-05 V with the largest step, h = 0.2 s, while Euler still has an error of 2.32e-02 V with the smallest step, h = 0.025 s. Limitation: a real source has some internal resistance, which makes the real time constant slightly longer, so a real circuit charges a little more slowly than this model.

All numbers on this page are printed by `code/numerical.py`.

[Back to home](index.md)
