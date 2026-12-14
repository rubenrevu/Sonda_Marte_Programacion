import numpy as np

def derivar(y: np.ndarray, x: np.ndarray) -> np.ndarray:
    derivada = np.empty_like(y, dtype=float)
    derivada[1:-1] = (y[2:] - y[:-2]) / (x[2:] - x[:-2]) #Centrada
    derivada[0] = (y[1] - y[0]) / (x[1] - x[0]) #Adelantada
    derivada[-1] = (y[-1] - y[-2]) / (x[-1] - x[-2]) #Atrasada
    return derivada


def calcular_error(a_numerica: np.ndarray, a_exacta: np.ndarray) -> np.ndarray:
    return np.abs(a_numerica - a_exacta)


def buscar_maximo(t,a):
    i_max = np.argmax(a)
    return i_max, t[i_max], a[i_max]