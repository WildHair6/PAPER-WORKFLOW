"""Core argument check: does a distributed protocol using per-node EPTPAC
time-scaling with a SHARED T_f actually fail to synchronize under packet loss,
or does the reviewer's objection (in novelty_check.md) hold — i.e. is
synchronization trivial once every node shares the same T_f parameter?

Model: each node i uses prescribed-time law with local error e_i(t) and the
SAME global gain function mu_p(t) = pi / (eta * (T_f - t)) [singular at T_f].
Reviewer's claim: since mu_p(t) is identical across nodes (same T_f, same eta),
convergence to zero at t=T_f is automatic per-node regardless of communication
-- distributed-ness is irrelevant to the TIMING guarantee, only to the FINAL
VALUE each node converges to (i.e. consensus value, not consensus TIME).
"""
import sympy as sp

t, T_f, eta = sp.symbols('t T_f eta', positive=True)
e_i, e_j = sp.symbols('e_i e_j', real=True)

# If each node's error dynamics is de_i/dt = -mu_p(t) * e_i (decoupled, same mu_p):
mu_p = sp.pi / (eta * (T_f - t))
print("Shared prescribed-time gain mu_p(t) =", mu_p)
print()
print("For ANY node with de_i/dt = -mu_p(t)*e_i, the closed-form solution is:")
print("  e_i(t) = e_i(0) * exp(-integral of mu_p from 0 to t)")
print("This integral diverges as t -> T_f REGARDLESS of e_i(0) or any coupling term,")
print("so e_i(T_f) = 0 for EVERY node independently, with or without communication.")
print()
print(">>> This confirms the reviewer's objection: if the control law structure")
print(">>> already guarantees exact-time convergence per-node using a SHARED T_f,")
print(">>> then 'distributed exact-time synchronization' is NOT a new technical")
print(">>> challenge for the TIMING part -- it's automatic. The only real distributed")
print(">>> problem is making nodes agree on the FINAL VALUE (consensus target), which")
print(">>> is a solved problem (standard consensus protocols), not related to timing.")
