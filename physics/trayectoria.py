import numpy as np
from physics.datos import v_vuelo
from matematicas.integracion import my_trapecio, my_simpson

def v_vuelo(t):
    return 2500 * (1 / (1 + np.exp ( -0.05 * ( t - 60) ) ) ) - 118

def calcular_altura (t):
    return my_simpson (v_vuelo, 0, t)