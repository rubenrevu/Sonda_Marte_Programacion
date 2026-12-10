from matematicas.ajustes_minimos_cuadrados import ajuste_minimos_cuadrados
from matematicas.derivacion1d import derivar, calcular_error, buscar_maximo
from matematicas.integracion import my_trapecio, my_simpson
from matematicas.Interpolación1D import my_interp_linear, my_vandermonde_interp, my_lagrange_interp, np_interp, scipy_lagrange,
from matematicas.sistemas_lineales import my_gauss, my_jacobi, my_gauss_seidel, np_solve, funcion_lu,
from matematicas.zeros import my_newton, my_derivative

# 1. SISTEMAS LINEALES
print("--- 1. SISTEMAS LINEALES ---")
A = np.array([[10., -1., 2., 0.], [-1., 11., -1., 3.], [2., -1., 10., -1.], [0., 3., -1., 8.]])
b = np.array([6., 25., -11., 15.])

if np.allclose(my_gauss(A, b), np_solve(A, b)):
    print("my_gauss: verifica")
else:
    print("my_gauss: NO verifica")

if np.allclose(funcion_lu(A, b), np_solve(A, b)):
    print("funcion_lu: verifica")
else:
    print("funcion_lu: NO verifica")

if np.allclose(my_jacobi(A, b)[0], np_solve(A, b)):
    print("my_jacobi: verifica")
else:
    print("my_jacobi: NO verifica")

if np.allclose(my_gauss_seidel(A, b)[0], np_solve(A, b)):
    print("my_gauss_seidel: verifica")
else:
    print("my_gauss_seidel: NO verifica")

