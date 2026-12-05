import numpy as np
import matematicas.sistemas_lineales as mm #Fichero de este apartado en math 

def resolver_balance_masas():   #Sistema de ecuaciones lineales
    """Balance de masas de propelente: A m = b."""
    A = np.array([[1, 1, 1], [1, 1, -1], [1, -2, 0]], float)
    b = np.array([50000, 15000, 0], float)
    x = mm.my_gauss(A, b)                          #my_gauss
    e_np = np.linalg.norm(x - mm.np_solve(A, b))   #gauss de numpy
    e_lu = np.linalg.norm(x - mm.funcion_lu(A, b)) #LU de numpy
    return {"x": x} #Devuelve la x  calculada con my_gauss
