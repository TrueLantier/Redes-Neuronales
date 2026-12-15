import numpy as np


def crear_red(n_entradas=784, n_ocultas=128, n_salidas=10, semilla=0):
    rng = np.random.default_rng(semilla)
    # Pesos aleatorios pequeños para romper la simetría; sesgos en cero
    W1 = rng.normal(0, 1 / np.sqrt(n_entradas), (n_ocultas, n_entradas))
    b1 = np.zeros(n_ocultas)
    W2 = rng.normal(0, 1 / np.sqrt(n_ocultas), (n_salidas, n_ocultas))
    b2 = np.zeros(n_salidas)
    return W1, b1, W2, b2


def salida(red, x):
    """Forward de una imagen. Devuelve la capa oculta y la salida."""
    W1, b1, W2, b2 = red
    h = np.tanh(W1 @ x + b1)                # (128,)
    y = W2 @ h + b2                         # (10,) lineal
    return h, y


def corregir(red, x, d, alfa):
    """Backpropagation con una imagen. Modifica la red."""
    W1, b1, W2, b2 = red
    h, y = salida(red, x)

    error = d - y                               # (10,)
    # Culpa de cada neurona oculta, por la derivada de tanh.
    # Se calcula ANTES de modificar W2.
    delta = (W2.T @ error) * (1 - h ** 2)       # (128,)

    W2 += alfa * np.outer(error, h)             # (10, 128)
    b2 += alfa * error
    W1 += alfa * np.outer(delta, x)             # (128, 784)
    b1 += alfa * delta
    return np.sum(error ** 2)


def entrenar(X, y, epocas=10, alfa=0.01, n_ocultas=128):
    red = crear_red(n_entradas=X.shape[1], n_ocultas=n_ocultas)
    deseadas = np.eye(10)[y]
    rng = np.random.default_rng(0)

    for epoca in range(epocas):
        suma = 0.0
        for i in rng.permutation(len(X)):
            suma += corregir(red, X[i], deseadas[i], alfa)
        print(f"Época {epoca + 1}: error cuadrático medio = {suma / len(X):.4f}")

    return red


def predecir(red, X):
    """Gana la neurona con mayor salida. Acepta una imagen o muchas."""
    W1, b1, W2, b2 = red
    H = np.tanh(X @ W1.T + b1)
    return np.argmax(H @ W2.T + b2, axis=-1)


def guardar(ruta, red):
    W1, b1, W2, b2 = red
    np.savez(ruta, W1=W1, b1=b1, W2=W2, b2=b2)


def cargar_pesos(ruta):
    p = np.load(ruta)
    return p["W1"], p["b1"], p["W2"], p["b2"]
