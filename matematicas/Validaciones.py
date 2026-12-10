import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from matematicas.ajustes_minimos_cuadrados import ajuste_minimos_cuadrados
from matematicas.derivacion1d import derivar, calcular_error, buscar_maximo
from matematicas.integracion import my_trapecio, my_simpson
from matematicas.Interpolación1D import my_interp_linear, my_vandermonde_interp, my_lagrange_interp, np_interp, scipy_lagrange
from matematicas.sistemas_lineales import my_gauss, my_jacobi, my_gauss_seidel, np_solve, funcion_lu
from matematicas.zeros import my_newton, my_derivative
import numpy as np
from scipy.integrate import quad
from scipy.optimize import root_scalar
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

# 3. INTEGRACIÓN
t_fin = 60.0
ref_altura, _ = quad(v_vuelo, 0, t_fin)
if np.isclose(my_trapecio(v_vuelo, 0, t_fin), ref_altura, atol=1e-2):
    print("my_trapecio vs quad: verifica")
else:
    print("my_trapecio vs quad: NO verifica")

if np.isclose(my_simpson(v_vuelo, 0, t_fin), ref_altura, atol=1e-6):
    print("my_simpson vs quad: verifica")
else:
    print("my_simpson vs quad: NO verifica")
    
# 4. DERIVACIÓN 1D 
v_datos = v_vuelo(t_vuelo)
a_num = derivar(v_datos, t_vuelo)
a_np = np.gradient(v_datos, t_vuelo)
a_ex = aceleracion_analitica(t_vuelo)

if np.allclose(a_num, a_np, atol=1e-12):
    print("derivar vs np.gradient: verifica")
else:
    print("derivar vs np.gradient: NO verifica")

if np.allclose(calcular_error(a_num, a_ex), np.abs(a_num - a_ex)):
    print("calcular_error: verifica")
else:
    print("calcular_error: NO verifica")

if np.allclose(buscar_maximo(t_vuelo, a_num)[1:], buscar_maximo(t_vuelo, a_ex)[1:], atol=1e-2):
    print("buscar_maximo: verifica")
else:
    print("buscar_maximo: NO verifica")

# 5. zeros
f_crit = lambda t: v_vuelo(t) - 340.0

if np.isclose(my_derivative(f_crit, 30.0), aceleracion_analitica(30.0), atol=1e-6):
    print("my_derivative vs aceleracion_analitica: verifica")
else:
    print("my_derivative vs aceleracion_analitica: NO verifica")

t_scipy = root_scalar(f_crit, x0=30.0, fprime=aceleracion_analitica, method="newton").root
if np.isclose(my_newton(f_crit, 30.0), t_scipy):
    print("my_newton vs root_scalar: verifica")
else:
    print("my_newton vs root_scalar: NO verifica")

# 6. MÍNIMOS CUADRADOS 
if np.allclose(ajuste_minimos_cuadrados(V_sensor, P_sensor), np.polyfit(V_sensor, P_sensor, 1)):
    print("ajuste_minimos_cuadrados vs np.polyfit: verifica")
else:
    print("ajuste_minimos_cuadrados vs np.polyfit: NO verifica")
