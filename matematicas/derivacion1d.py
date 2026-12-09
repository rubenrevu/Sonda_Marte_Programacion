import numpy as np

def calcular_aceleracion(t, v):
    a = np.empty_like (v, dtype=float)
    a[1:-1] = (v[2:] - v[:-2]) / (t[2:] - t[:-2])   # centrales
    a[0] = (v[1] - v[0]) / (t[1] - t[0])            # adelantada
    a[-1] = (v[-1] - v[-2]) / (t[-1] - t[-2])       # atrasadas
    return a


def aceleracion_analitica(t):
    k = 0.05
    e = np.exp(-k * (t - 60))
    return 2500 * k * e / (1 + e) ** 2


def calcular_error(a_numerica, a_exacta):
    """Error absoluto punto a punto entre la derivada numérica y la exacta."""
    return np.abs(a_numerica - a_exacta)


def buscar_maximo(t, a):
    """Devuelve (índice, instante, valor) de la aceleración máxima."""
    i_max = np.argmax(a)
    return i_max, t[i_max], a[i_max]