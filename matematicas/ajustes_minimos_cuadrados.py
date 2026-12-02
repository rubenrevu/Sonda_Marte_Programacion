import numpy as np
from matematicas.integracion import integracion_trapecio

def ajuste_minimos_cuadrados(x: np.ndarray, y: np.ndarray) -> tuple[float, float]: #Ajuste y=mx+b
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)

    n = x.size
    if n < 2:
        raise ValueError("Hacen falta al menos 2 puntos para 1 recta")
    if y.size != n:
        raise ValueError("Debe haber un mismo nmuero de valores de x e y")

    suma_x = np.sum(x)
    suma_y = np.sum(y)
    suma_xy = np.sum(x * y)
    suma_x2 = np.sum(x ** 2)

    denominador = n * suma_x2 - suma_x ** 2
    if np.isclose(denominador, 0.0):
        raise ValueError("No se puede ajustar una recta")

    m = (n * suma_xy - suma_x * suma_y) / denominador #Pendiente
    b = (suma_y - m * suma_x) / n #Ordneada

    return float(m), float(b)