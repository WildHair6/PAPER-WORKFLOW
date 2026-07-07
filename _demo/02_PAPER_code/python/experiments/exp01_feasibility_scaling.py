"""exp01: Feasible terminal time scaling under single-axis actuator
authority loss (fault fraction k). Ports the idea-A sandbox toy derivation
(01_IDEA/ideas/idea-A_pt-actuator-fault/derivation/toy_feasibility.py) into
the paper's reproducible experiment pipeline.

Output: code/results/exp01_feasibility_scaling.csv
"""
import numpy as np
import pathlib

THETA0 = 1.2       # rad, representative slew angle
J = 15.0            # kg*m^2, representative single-axis inertia
TAU_MAX = 0.15       # N*m, representative wheel torque limit

def Tf_min(theta0, J, tau_avail):
    return np.sqrt(16 * theta0 * J / tau_avail)

k_values = np.linspace(0.05, 1.0, 40)
Tf_healthy = Tf_min(THETA0, J, TAU_MAX)
Tf_faulty = np.array([Tf_min(THETA0, J, k * TAU_MAX) for k in k_values])
ratio = Tf_faulty / Tf_healthy

out_dir = pathlib.Path(__file__).resolve().parents[2] / "results"
out_dir.mkdir(exist_ok=True)
out_file = out_dir / "exp01_feasibility_scaling.csv"
with open(out_file, "w", encoding="utf-8") as f:
    f.write("k,Tf_faulty_s,ratio_to_healthy\n")
    for k, tf, r in zip(k_values, Tf_faulty, ratio):
        f.write(f"{k:.4f},{tf:.4f},{r:.4f}\n")

print(f"Tf_healthy = {Tf_healthy:.3f} s")
print(f"wrote {len(k_values)} rows to {out_file}")
