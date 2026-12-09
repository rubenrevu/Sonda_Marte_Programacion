def my_newton (f, x0): #Funcion, semilla
    x = x0
    dx = 1
    n_iteraciones = 0
    while abs(dx)>1e-10 and n_iteraciones < 100:
        dx = - f(x) / my_derivative (f,x)
        x = x+dx
        n_iteraciones+= 1
    return x
def my_derivative (f, x): #Funcion, punto
    h = 1e-3
    return ((f(x+h)- f(x-h))/(2*h))