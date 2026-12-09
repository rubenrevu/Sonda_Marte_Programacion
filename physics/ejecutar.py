from .balance_masas import resolver_balance_masas
from .aceleracion_estructural import calcular_aceleracion_estructural
from .datos import P_sensor, V_sensor, t_vuelo, v_vuelo
from .densidad_atmosferica import calcular_densidad_atmosferica
from .instante_critico import funcion_velocidad, resolver_instante_critico
from .sensor_presion import calibracion_sensor
from .trayectoria import calcular_altura

def ejecutar_calculos():
  pendiente, ordenada = calibracion_sensor(V_sensor, P_sensor)
  altura = calcular_altura(t_vuelo)
  densidad = calcular_densidad_atmosferica(altura)
  aceleracion = calcular_aceleracion_estructural(t_vuelo, v_vuelo(t_vuelo))

  return {
      "masas": resolver_balance_masas()["x"],
      "V_sensor": V_sensor,
      "P_sensor": P_sensor,
      "pendiente": pendiente,
      "ordenada": ordenada,
      "t_vuelo": t_vuelo,
      "altura": altura,
      "densidad": densidad,
      "aceleracion": aceleracion,
      "resolver_instante_critico": resolver_instante_critico,
      "funcion_velocidad": funcion_velocidad,
  }
