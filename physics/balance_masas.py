import numpy as np
import matematicas.sistemas_lineales as mm #Fichero de este apartado en math 

def resolver_balance_masas():   #Sistema de ecuaciones lineales
    """Balance de masas de propelente: A m = b."""
    A = np.array([[1, 1, 1], [1, 1, -1], [1, -2, 0]], float)
    b = np.array([50000, 15000, 0], float)
    x = mm.my_gauss(A, b)                          #my_gauss
    e_np = np.linalg.norm(x - mm.np_solve(A, b))   #gauss de numpy
    e_lu = np.linalg.norm(x - mm.funcion_lu(A, b)) #LU de numpy
    # Jacobi/GS necesitan diagonal no nula asi que se permutan las filas [2, 1, 0]
    p = [2, 1, 0]
    _, it_j, ok_j = mm.my_jacobi(A[p], b[p])    #_ = resultado(despreciable, ya esta calculado arriba), it_j = iteraciones de jacobi, ok_j, si converge o no jacobi
    _, it_g, ok_g = mm.my_gauss_seidel(A[p], b[p])  #Igual que jacobi, pero g de gauss-seidel
    estado = lambda ok, it: f"converge en {it} it." if ok else "NO converge"
    texto = [    #Este texto saldria debajo del gráfico cuando lo ejecutes (se puede cambiar) 
        f"m1 = {x[0]:.1f} kg   m2 = {x[1]:.1f} kg   m3 = {x[2]:.1f} kg   (suma = {x.sum():.0f} kg)",
        "Interpretación: m1 = 2·m2 y m1+m2 supera a m3 en 15 t; reparto coherente con unas "
        "50 t de propergol en una primera etapa pesada.",
        f"Verificación: |Gauss propio − numpy.solve| = {e_np:.1e};  |Gauss propio − LU scipy| = {e_lu:.1e}.",
        f"Métodos iterativos: Jacobi {estado(ok_j, it_j)}; Gauss-Seidel {estado(ok_g, it_g)} "
        "(la matriz no es diagonalmente dominante: no está garantizada la convergencia).",
    ]
    return {"x": x,"texto": texto} #Devuelve la x  calculada con my_gauss y el texto