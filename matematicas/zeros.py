def my_newton (f, x0): #Funcion, derivada funcion, semilla
    x = x0
    dx = 1
    n_iteraciones = 0
    while abs(dx)>1e-10 and n_iteraciones < 100:
        dx = - f(x) / my_derivative (f,x)
        x = x+dx
        n_iteraciones+= 1
    return x
def my_derivative (f,x):
    h = 1e-3
    return ((f(x+h)- f(x-h))/(2*h))

# #EJEMPLO
# t = lambda x: x**3 - x -2 
# d = lambda x: 3*x**2 - 1
# resultado = my_newton (t,1)
# print (resultado)