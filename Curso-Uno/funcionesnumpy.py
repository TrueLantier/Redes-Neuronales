import numpy as np

"""
1 Creación y manipulación de arrays.
"""
print("1:")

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
print(f"\n2:")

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

print(np.sum(matriz, axis=0)) # Especificar ejes -> filas.
print(np.sum(matriz, axis=1))

errores = np.array([0.2, 0.4, 0.1, 0.3])
media = np.mean(errores)

### mse = np.mean((salidas_reales - salidas_predichas) ** 2) ### MSE

valores = np.array([0.2, 0.8, 0.4, 0.1])

print(np.max(valores))  # 0.8
print(np.min(valores))  # 0.1

probabilidades = np.array([0.1, 0.7, 0.2])
clase = np.argmax(probabilidades) # Índice del valor máximo

errores = np.array([-0.5, 0.2, -0.1])
print(np.abs(errores)) # Valor absoluto

"""
3 Generación de números aleatorios
"""
print(f"\n3:")

rng = np.random.default_rng()
pesos = rng.random((3, 2)) # Valores "aleatorios" con distribución uniforme entre 0 y 1.
print(pesos)

# Genera valores siguiendo una distribución normal (gaussiana).
# rng.normal(loc, scale, size)
# - loc: media de la distribución.
# - scale: desviación estándar.
# - size: dimensiones del array que queremos generar.
pesos = rng.normal(0, 0.1, size=(3, 2))

indices = rng.integers(0, 100, size=10) # Genera números enteros aleatorios
datos = np.array([1, 2, 3, 4, 5])
rng.shuffle(datos) # Mezcla los elementos de un array, modifica original
datos = np.array([1, 2, 3, 4, 5])
mezclados = rng.permutation(datos) # No modifica original

"""
4 Funciones matemáticas y funciones de activación
"""
print(f"\n4:")

x = np.array([0, 1, 2])
print(np.exp(x)) # Exponencial e de cada elemento del array

def sigmoid(x):
    return 1 / (1 + np.exp(-x)) # Sigmoide logarítmica

resultado = np.tanh(x) # Tangente hiperbólica

x = np.array([-2, -1, 0, 1, 2])
resultado = np.maximum(0, x) # ReLu
def relu(x):
    return np.maximum(0, x)
print(resultado)

x = np.array([-2, -1, 0, 1, 2])
resultado = np.clip(x, 0, 1) # Limita los valores de un array a un intervalo determinado.
print(resultado)

x = 10
resultado = np.log(x) # ln(x)
np.sqrt(x)
np.square(x)

"""
5 Manipulación de dimensiones
"""
print(f"\n5:")

matriz = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
print(matriz.shape) # Devolver dimensiones del array.
print(matriz.ndim) # Número de dimensiones.
print(matriz.size) # Número de elementos.

datos = np.array([1, 2, 3, 4, 5, 6])
matriz = datos.reshape(2, 3) # Modificar la forma del array sin cambiar sus elementos (2,3).
x = np.array([1, 2, 3])
resultado = np.expand_dims(x, axis=0) # Añade una dimensión en una posición determinada.

a = np.array([1, 2])
b = np.array([3, 4])
resultado = np.concatenate((a, b)) # Permite unir arrays existentes.
# También puedes utilizar np.vstack() para unir verticalmente o np.hstack() para unir horizontalmente.

"""
6 Broadcasting, tipos de datos e indexación
"""
print(f"\n6:")

X = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
X[1, 2] # Elemento de fila 1 y columna 2.
X[:, 1] # Seleccionar columna.
b = np.array([10, 20, 30])
print(X + b)
X = np.array([1, 2, 3])
print(X.dtype) # Devuelve el tipo de dato de los elementos del array.
X = np.array([1, 2, 3], dtype=np.float64) # Se puede especificar

X = np.array([1, 5, 8, 2, 9])
resultado = X[X > 5] # Indexación booleana. Permite seleccionar elementos que cumplan determinadas condiciones.

"""

import numpy as np

# Generador de números aleatorios
rng = np.random.default_rng(42)

# Entradas de la neurona
X = np.array([0.5, 0.8, 0.2])

# Inicialización de pesos
W = rng.normal(0, 0.1, size=3)

# Sesgo
b = 0.1

# Suma ponderada
z = np.dot(X, W) + b

# Función de activación
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

# Salida de la neurona
y = sigmoid(z)

print("Entradas:", X)
print("Pesos:", W)
print("Suma ponderada:", z)
print("Salida:", y)

"""