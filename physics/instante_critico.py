from matematicas.zeros import my_newton
import math

v_target=340
def funcion_velocidad (t):
   v = 2500*(1/(1+math.e**(-0.05*(t-60)))) - 118
   return v
def resolver_instante_critico (v_target):
    f = lambda t: funcion_velocidad(t) - v_target
    return my_newton (f, 30)

##REVISADA, FUNCIONA 