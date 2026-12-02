import numpy as np
from matematicas.ajustes_minimos_cuadrados import ajuste_minimos_cuadrados
from physics.datos import V_sensor, P_sensor

def calibracion_sensor(V_sensor: np.ndarray, P_sensor: np.ndarray) -> tuple[float, float]:
    teta_1, teta_0 = ajuste_minimos_cuadrados(V_sensor, P_sensor)
    return teta_1, teta_0