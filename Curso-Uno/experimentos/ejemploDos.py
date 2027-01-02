import numpy as np

"""
Clasificar libros en 2 formas usando el perceptrón.
"""

tests = np.array([
    [4.5,  9],    # p8
    [1.0,  4],   # p2
    [0.8, 12],   # p4
    [4.9,  1],   # p5
    [9.2,  2],   # p6
    [3.0,  10],   # p3
    [6.6,  6],   # p7
    [0.6,  2]   # p1
])

testsRespuestas = np.array([
    [1, 1],
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 0],
    [0, 1],
    [1, 1],
    [0, 0],
])

casos = np.array([
    [0.7,  3],   # p1
    [1.5,  5],   # p2
    [2.0,  9],   # p3
    [0.9, 11],   # p4
    [4.2,  0],   # p5
    [2.2,  1],   # p6
    [3.6,  7],   # p7
    [4.5,  6]    # p8
])

casosRespuestas = np.array([
    [0, 0],
    [0, 0],
    [0, 1],
    [0, 1],
    [1, 0],
    [1, 0],
    [1, 1],
    [1, 1]
])

rng = np.random.default_rng(4)
W = rng.random((2, 2))
b = np.zeros(2)
lr = 1.0
nulo = np.zeros(2).T

def hardlim(n):
    return np.where(n >= 0, 1.0, 0.0)

for i in range(1000):
    errores = 0
    for x, y in zip(casos, casosRespuestas):
        predicción = hardlim(x @ W + b)
        e = y - predicción
        if np.any(e != 0):
            W = W + lr * np.outer(x, e)
            b = b + lr * e
            errores += 1
    if errores == 0:
        print("Salió sin errores.")
        break

print("W =", W, " b =", b)
resultado = np.array([hardlim(x @ W + b) for x in tests])
print("Predicciones tests:", resultado)
print("Esperado tests:    ", testsRespuestas)

aciertos = np.all(resultado == testsRespuestas, axis=1)
print("Aciertos:", np.sum(aciertos), "/", len(tests))