import numpy as np
from matematicas.derivacion1d import buscar_maximo, calcular_aceleracion, calcular_error

def aceleracion_analitica(t):
    k = 0.05
    e = np.exp(-k * (t - 60))
    return 2500 * k * e / (1 + e) ** 2

def calcular_aceleracion_estructural(t, v):
    a = calcular_aceleracion(t, v)
    a_exacta = aceleracion_analitica(t)
    error = calcular_error(a, a_exacta)
    i_max, t_max, a_max = buscar_maximo(t, a)

    return {
        "t": t,
        "a": a,
        "a_exacta": a_exacta,
        "error": error,
        "i_max": i_max,
        "t_max": t_max,
        "a_max": a_max,
        "g0": 9.81,
    }