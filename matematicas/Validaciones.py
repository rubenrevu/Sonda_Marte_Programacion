from matematicas.ajustes_minimos_cuadrados import ajuste_minimos_cuadrados
from matematicas.derivacion1d import derivar, calcular_error, buscar_maximo
from matematicas.integracion import my_trapecio, my_simpson
from matematicas.Interpolación1D import my_interp_linear, my_vandermonde_interp, my_lagrange_interp, np_interp, scipy_lagrange
from matematicas.sistemas_lineales import my_gauss, my_jacobi, my_gauss_seidel, np_solve, funcion_lu
from matematicas.zeros import my_newton, my_derivative
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import numpy as np
from physics.datos import V_sensor, P_sensor, altitudes_tab, densidades_tab, t_vuelo, v_vuelo
from physics.aceleracion_estructural import aceleracion_analitica
from physics.trayectoria import calcular_altura

# 1. SISTEMAS LINEALES 
A_masas = np.array([[1, 1, 1], [1, 1, -1], [1, -2, 0]], float)
b_masas = np.array([50000, 15000, 0], float)

if np.allclose(my_gauss(A_masas, b_masas), np_solve(A_masas, b_masas)):
    print("my_gauss vs np_solve: verifica")
else:
    print("my_gauss vs np_solve: NO verifica")

if np.allclose(funcion_lu(A_masas, b_masas), np_solve(A_masas, b_masas)):
    print("funcion_lu vs np_solve: verifica")
else:
    print("funcion_lu vs np_solve: NO verifica")

A_dd = np.array([[10., -1., 2.], [-1., 11., -1.], [2., -1., 10.]]) #Otras matrices para no tener el 0 en la diagonal o que no converja.
b_dd = np.array([6., 25., -11.])

if np.allclose(my_jacobi(A_dd, b_dd)[0], np_solve(A_dd, b_dd)):
    print("my_jacobi vs np_solve: verifica")
else:
    print("my_jacobi vs np_solve: NO verifica")

if np.allclose(my_gauss_seidel(A_dd, b_dd)[0], np_solve(A_dd, b_dd)):
    print("my_gauss_seidel vs np_solve: verifica")
else:
    print("my_gauss_seidel vs np_solve: NO verifica")

# 2. INTERPOLACIÓN 1D 
h_prueba = np.array([2500., 7500., 12500., 22500.])
if np.allclose(my_interp_linear(h_prueba, altitudes_tab, densidades_tab),
               np_interp(h_prueba, altitudes_tab, densidades_tab)):
    print("my_interp_linear vs np_interp: verifica")
else:
    print("my_interp_linear vs np_interp: NO verifica")

if np.allclose(my_vandermonde_interp(altitudes_tab, densidades_tab, h_prueba),
               scipy_lagrange(altitudes_tab, densidades_tab, h_prueba)):
    print("my_vandermonde_interp vs scipy_lagrange: verifica")
else:
    print("my_vandermonde_interp vs scipy_lagrange: NO verifica")

if np.allclose(my_lagrange_interp(altitudes_tab, densidades_tab, h_prueba),
               scipy_lagrange(altitudes_tab, densidades_tab, h_prueba)):
    print("my_lagrange_interp vs scipy_lagrange: verifica")
else:
    print("my_lagrange_interp vs scipy_lagrange: NO verifica")
