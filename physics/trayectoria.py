import numpy as np
from physics.datos import v_vuelo
from matematicas.integracion import my_trapecio, my_simpson

def v_vuelo(t):
    return 2500 * (1 / (1 + np.exp ( -0.05 * ( t - 60) ) ) ) - 118

def calcular_altura (t):
    integrar = np.vectorize(lambda b: my_simpson(v_vuelo, 0, b)) #Porque simpson no coge arrays, separamos y evaluamos en t
    altura = np.asarray(integrar(t)).ravel() #Nos hace una array con las alturas y ponemos como array de 1D porque no uban las graficas
    return altura
