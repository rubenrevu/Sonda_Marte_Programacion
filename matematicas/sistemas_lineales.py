import numpy as np
from scipy.linalg import lu_factor, lu_solve

def my_gauss(A: np.ndarray, b: np.ndarray) -> np.ndarray:
    A = np.array(A, dtype=float)
    b = np.array(b, dtype=float)
    N = len(b)
    if A.shape != (N, N): #si no es cuadrada no funciona
        raise ValueError("A debe ser cuadrada (N x N) y b de tamaño N")
    s = np.max(np.abs(A), axis=1)                   
    if np.any(s == 0): #si su determinante es 0 tiene infinitas soluciones y no funciona
        raise ValueError("Matriz singular")

    M = np.column_stack((A, b))                     
    for i in range(N):
        k = i + np.argmax(np.abs(M[i:, i]) / s[i:]) 
        if M[k, i] == 0:
            raise ValueError("Det = 0 y tiene infinitas soluciones")
        M[[i, k]] = M[[k, i]]                        
        s[[i, k]] = s[[k, i]]                        
        M[i] /= M[i, i]                             
        f = M[:, i].copy()
        f[i] = 0                                     
        M -= f[:, None] * M[i]                       
    return M[:, N]     

def my_jacobi(A, b, tol=1e-10, max_iter=500):
    A = np.asarray(A, float)  #Pasar a float por las divisiones
    b = np.asarray(b, float)  
    D = np.diag(A)
    R = A - np.diagflat(D)
    x = np.zeros_like(b)
    with np.errstate(all="ignore"):   #Por si hay alguna indeterminacion que las evite y en physics permutamos las filas o columnas para que de bien la solucion
        for k in range(1, max_iter + 1):   #Este bucle controla las iteraciones del algoritmo, asi que sí vale
            xn = (b - R @ x) / D
            err = np.linalg.norm(xn - x)
            x = xn
            if not np.isfinite(err) or err > 1e100:
                return x, k, False
            if err < tol:
                return x, k, True
    return x, max_iter, False   #guarda es resultado, las iteraciones que hace y si converge o no

def my_gauss_seidel(A, b, tol=1e-10, max_iter=500):
    A = np.asarray(A, float)
    b = np.asarray(b, float)
    N = len(b)
    x = np.zeros(N)
    with np.errstate(all="ignore"):   #Si hay alguna indeterminacion, la ignora (Lo solucionamos con la permutación en physics)
        for k in range(1, max_iter + 1):
            x_old = x.copy()
            for i in range(N):   #Bucle matemáticamente necesario por la dependencia secuencial
                x[i] = (b[i] - A[i, :i] @ x[:i] - A[i, i + 1:] @ x[i + 1:]) / A[i, i]
            err = np.linalg.norm(x - x_old)
            if not np.isfinite(err) or err > 1e100:
                return x, k, False
            if err < tol:
                return x, k, True
    return x, max_iter, False   #como gauss, guarda el resultado, las iteraciones que hace y si converge o no con un booleano

#Gauss de numpy
def np_solve(A, b):
    return np.linalg.solve(A, b)

def funcion_lu(A, b):
    lu, piv = lu_factor(A)
    return lu_solve((lu, piv), b)