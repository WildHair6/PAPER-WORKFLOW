"""Toy derivation: does a single reaction-wheel failure cause the feasible
terminal time T_f,min to grow NONLINEARLY (as claimed in novelty_check.md),
or just linearly / by a constant offset?

Simplified single-axis bang-bang model (same spirit as EPTPAC Appendix B):
  theta0 = angle to cover on the affected axis
  J      = axis inertia
  tau_max = per-wheel torque limit

Healthy: axis has its own dedicated wheel -> tau_avail = tau_max
Faulty:  dedicated wheel dead -> axis must be actuated by projecting torque
         from the other two (non-orthogonal / skew redundant mounting),
         available torque on the affected axis drops to tau_avail = k * tau_max
         where k in (0,1) is the projection efficiency loss factor.
"""
import sympy as sp

theta0, J, tau_max, k = sp.symbols('theta0 J tau_max k', positive=True)

# Bang-bang minimum time estimate (standard double-integrator result):
# theta0 = (1/2) * (tau_avail/J) * (Tf_min/2)^2  =>  Tf_min = sqrt(16*theta0*J/tau_avail)
def Tf_min(tau_avail):
    return sp.sqrt(16*theta0*J/tau_avail)

Tf_healthy = Tf_min(tau_max)
Tf_faulty = Tf_min(k*tau_max)

ratio = sp.simplify(Tf_faulty / Tf_healthy)
print("T_f,min healthy   :", Tf_healthy)
print("T_f,min faulty    :", Tf_faulty)
print("ratio faulty/healthy =", ratio)
print()
print("=> ratio depends on 1/sqrt(k), i.e. INVERSE SQUARE ROOT in efficiency loss k.")
print("   This IS nonlinear in k, but let's check exactly what 'nonlinear in the fault'")
print("   should mean: as k -> 0 (near-total loss of authority on that axis),")
print("   Tf_min -> infinity like k^(-1/2). Confirm blow-up rate:")

k_val = sp.Rational(1, 10)
print(f"\nAt k={k_val} (90% authority loss): ratio = {ratio.subs(k, k_val)} = {float(ratio.subs(k, k_val)):.3f}x")
k_val2 = sp.Rational(1, 2)
print(f"At k={k_val2} (50% authority loss): ratio = {ratio.subs(k, k_val2)} = {float(ratio.subs(k, k_val2)):.3f}x")
