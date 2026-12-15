import numpy as np


def crear_red(n_neuronas=10, n_entradas=784):
    W = np.zeros((n_neuronas, n_entradas))  # una fila de pesos por neurona
    b = np.zeros(n_neuronas)                # un sesgo por neurona
    return W, b


def salida(W, b, x):
    """Salida lineal (sin escalón) de las 10 neuronas para una imagen."""
    return W @ x + b


def corregir(W, b, x, d, alfa):
    """Regla de Widrow-Hoff con una imagen. Modifica W y b."""
    error = d - salida(W, b, x)             # (10,)
    W += alfa * np.outer(error, x)          # (10, 784)
    b += alfa * error                       # el sesgo tiene entrada fija 1
    return np.sum(error ** 2)


def entrenar(X, y, epocas=10, alfa=0.001):
    W, b = crear_red()
    deseadas = np.eye(10)[y]                # 3 -> [0,0,0,1,0,0,0,0,0,0]
    rng = np.random.default_rng(0)          # semilla: resultados repetibles

    for epoca in range(epocas):
        suma = 0.0
        for i in rng.permutation(len(X)):   # orden distinto en cada epoca
            suma += corregir(W, b, X[i], deseadas[i], alfa)
        print(f"Época {epoca + 1}: error cuadrático medio = {suma / len(X):.4f}")

    return W, b


def predecir(W, b, X):
    """Gana la neurona con mayor salida. Acepta una imagen o muchas."""
    return np.argmax(X @ W.T + b, axis=-1)


def guardar(ruta, W, b):
    np.savez(ruta, W=W, b=b)


def cargar_pesos(ruta):
    pesos = np.load(ruta)
    return pesos["W"], pesos["b"]
