##integracion numerica
import numpy as np
#Por trapecios

def my_trapecio (f,a,b): #De datos requiere una funcion, un inicio y un final (es uno definido)
    n = round((b-a)/1e-3) 
    if n < 1:
        raise ValueError("El intervlo para integrar es mas pequeño que el ancho de nuestro trapecio") 
    h = (b - a) / n
    #Sacamos los puntos en el eje x para cada trapecio
    x = a + h * np.arange(n+1) #CAMBIAR dx 
    y = f(x) #Sacams la altura de cada trapecio
    #Aplicamos la formula
    resultado = (h / 2) * (y[0] + 2 * np.sum(y[1:-1]) + y[-1])  #CAMBIAR dx
    return resultado


#Por simpson

def my_simpson (f,a,b): #Mismos datos, funcion, inicio y final
    n = round ((b-a)/1e-3) #Con el mismo numero de intervalos será más preciso
    if n<2:
        n=2
    if n%2 !=0:
        n = n + 1
    h = (b - a) / n
    x = a + h * np.arange(n+1) 
    y = f(x)
    resultado = (h / 3) * (y[0] + 4 * np.sum(y[1:-1:2]) + 2 * np.sum(y[2:-1:2]) + y[-1])
    return resultado

#Revisada, podriamos cambiar los intervalos