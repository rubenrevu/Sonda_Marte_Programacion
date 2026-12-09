from matematicas.derivacion1d import  aceleracion_analitica, buscar_maximo, calcular_aceleracion, calcular_error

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
