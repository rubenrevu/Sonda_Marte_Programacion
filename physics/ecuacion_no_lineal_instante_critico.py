from matematicas.zeros import my_newton
import math

v_target=340
def resolver_instante_critico (v_target):
    v = lambda t: 2500*(1/(1+math.e**(-0.05*(t-60)))) - 118
    f = lambda t: v(t) - v_target
    return my_newton (f, 30)

##REVISADA, FUNCIONA 