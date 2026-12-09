from matematicas.zeros import my_newton
import math
from physics.datos import v_vuelo
v_target=340

def resolver_instante_critico (v_target: float) -> float:
    f = lambda t: v_vuelo(t) - v_target
    return my_newton (f, 30)