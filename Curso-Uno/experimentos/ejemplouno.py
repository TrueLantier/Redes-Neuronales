from contextlib import nullcontext

import numpy as np

"""
Clasificar manzanas y piñas usando el perceptrón.
"""

tests = np.array([
    [2, 0], [1.8, 0.1], [0.7, 0.2],
    [0.2, -1], [0.3, -0.5], [0.42, -0.41]
])
respuestas = np.array([1, 1, 1, 0, 0, 0])

casos = np.array([
    [1.5, -0.3], [0.9, 0.05], [2.1, 0.2],
    [0.24, -0.87], [0.45, -0.60], [0.15, -0.43]
])
respuestasCasos = np.array([1, 1, 1, 0, 0, 0])

rng = np.random.default_rng(42)
W = rng.random(2)
b = 0.0
lr = 1.0 # Taza de aprendizaje (learning rate)
epocas = 0

def hardlim(n):
    return 1 if n >= 0 else 0

for i in range(100):
    errores = 0
    for x, y in zip(casos, respuestasCasos):
        # x es un vector columna.
        predicción = hardlim(x @ W + b)
        e = y - predicción
        if e != 0:
            W = W + lr * e * x
            b = b + lr * e
            errores += 1
    if errores == 0:
        epocas = i
        break

print(f"Convergió en {epocas} épocas")
print("W =", W, " b =", b)

resultado = np.array([hardlim(x @ W + b) for x in tests])
print("Predicciones casos:", resultado)
print("Esperado casos:    ", respuestas)
print("Aciertos:", np.sum(resultado == respuestas), "/", len(tests))
