from .balance_masas import resolver_balance_masas
from .datos import P_sensor, V_sensor, t_vuelo, v_vuelo
from .densidad_atmosferica import calcular_densidad_atmosferica
from .instante_critico import funcion_velocidad, resolver_instante_critico
from .sensor_presion import calibracion_sensor
from .trayectoria import calcular_altura
from matematicas.derivacion1d import (
    aceleracion_analitica,
    buscar_maximo,
    calcular_aceleracion,
    calcular_error,
)

def ejecutar_calculos():
  pendiente, ordenada = calibracion_sensor(V_sensor, P_sensor)
  altura = calcular_altura(t_vuelo)
  densidad = calcular_densidad_atmosferica(altura)

  aceleracion = calcular_aceleracion(t_vuelo, v_vuelo(t_vuelo))
  aceleracion_exacta = aceleracion_analitica(t_vuelo)
  error_aceleracion = calcular_error(aceleracion, aceleracion_exacta)
  indice_maximo, tiempo_maximo, aceleracion_maxima = buscar_maximo(
      t_vuelo, aceleracion
  )

  return {
      "masas": resolver_balance_masas()["x"],
      "V_sensor": V_sensor,
      "P_sensor": P_sensor,
      "pendiente": pendiente,
      "ordenada": ordenada,
      "t_vuelo": t_vuelo,
      "altura": altura,
      "densidad": densidad,
      "aceleracion": {
          "t": t_vuelo,
          "a": aceleracion,
          "a_exacta": aceleracion_exacta,
          "error": error_aceleracion,
          "i_max": indice_maximo,
          "t_max": tiempo_maximo,
          "a_max": aceleracion_maxima,
          "g0": 9.81,
      },
      "resolver_instante_critico": resolver_instante_critico,
      "funcion_velocidad": funcion_velocidad,
  }
