import numpy as np

"""
1 Creación y manipulación de arrays.
"""

entradas1 = np.array([0.5, 0.8, 0.2]) # Array. Formas distintas.
entradas2 = np.array((0.5, 0.8, 0.2))

pesos1 = np.array([ # Matriz
    [0.2, 0.4],
    [0.7, 0.1],
    [0.3, 0.9]
])


pesosCero = np.zeros((3, 2)) # Matriz rellena de ceros 3x2.
bias = np.ones((3, 2)) # Matriz rellena de unos 3x2.
matriz = np.full((3, 3), 10) # Inicializar todos los elementos con un valor específico.
números = np.arange(0, 10) # Generar secuencias numéricas --> [0 ... 10].
números = np.arange(0, 1, 0.1)
valores = np.linspace(0, 1, 5) # Generar valores uniformemente distribuidos en 2 extremos.

print(pesosCero)
print(bias)
print(matriz)
print(números)
print(valores)

"""
2 Operaciónes matemáticas y álgebra lineal.
"""

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(a + b)
print(a - b)
print(a * b)
print(a / b)

entradas3 = np.array([0.5, 0.8, 0.2])
pesos2 = np.array([0.4, 0.3, 0.9])
resultado1 = np.dot(entradas3, pesos2) # Producto escalar de vectores o producto matricial correspondiente.
resultado1 = entradas3 @ pesos2 # Más legible.
print(resultado1)

matriz = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
valores = np.array([1, 2, 3, 4])

print(matriz.T) # Traspuesta o cambiar dimensiones.
print(np.sum(valores)) # Sumar los valores.

matriz = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(np.sum(matriz, axis=0)) # Especificar ejes, filas.
print(np.sum(matriz, axis=1))

