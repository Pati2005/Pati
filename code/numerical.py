import math, platform
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

Vs, R, C, t_end = 5.0, 1000.0, 0.001, 1.0
g = lambda v: (Vs - v) / (R * C)
exact = lambda t: Vs * (1.0 - math.exp(-t / (R * C)))

def solve(h):
    n, ve, vr = int(round(t_end / h)), 0.0, 0.0
    ts, ves, vrs = [0.0], [0.0], [0.0]
    for i in range(1, n + 1):
        ve = ve + h * g(ve)
        k1 = g(vr); k2 = g(vr + 0.5*h*k1)
        k3 = g(vr + 0.5*h*k2); k4 = g(vr + h*k3)
        vr = vr + (h / 6.0) * (k1 + 2*k2 + 2*k3 + k4)
        ts.append(i * h); ves.append(ve); vrs.append(vr)
    return ts, ves, vrs
v_ex = exact(t_end)
print(f"Time constant tau = R*C = {R*C:.1f} s, dg/dV_C = -1/(R*C) = {-1/(R*C):.1f} s^-1")
print(f"Exact V_C(1.0 s) = {v_ex:.6f} V")
print("h (s) | Euler V_C(1.0) (V) | Euler error (V) | RK4 V_C(1.0) (V) | RK4 error (V)")
e_err, r_err = [], []
for h in [0.2, 0.1, 0.05, 0.025]:
    ts, ves, vrs = solve(h)
    ee, re = abs(ves[-1] - v_ex), abs(vrs[-1] - v_ex)
    e_err.append(ee); r_err.append(re)
    print(f"{h:.3f} | {ves[-1]:.6f} | {ee:.2e} | {vrs[-1]:.6f} | {re:.2e}")
    if h == 0.2:
        t_plot, ve_plot, vr_plot = ts, ves, vrs

er = [e_err[i]/e_err[i+1] for i in range(3)]
rr = [r_err[i]/r_err[i+1] for i in range(3)]
print(f"Euler ratios: {er[0]:.2f}, {er[1]:.2f}, {er[2]:.2f} (order {math.log2(er[-1]):.2f})")
print(f"RK4 ratios: {rr[0]:.1f}, {rr[1]:.1f}, {rr[2]:.1f} (order {math.log2(rr[-1]):.2f})")
tf = np.linspace(0, t_end, 200)
plt.plot(tf, [exact(t) for t in tf], label="Exact", lw=2)
plt.plot(t_plot, ve_plot, "o--", label="Forward Euler (h=0.2 s)")
plt.plot(t_plot, vr_plot, "s:", label="RK4 (h=0.2 s)")
plt.xlabel("Time t (s)"); plt.ylabel("Capacitor voltage V_C (V)")
plt.title("RC Charging Circuit"); plt.legend(); plt.grid(True)
plt.savefig("rc_charging.png", dpi=150, bbox_inches="tight")
print(f"Python {platform.python_version()}, NumPy {np.__version__}, Matplotlib {matplotlib.__version__}")
