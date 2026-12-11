from pathlib import Path
import numpy as np
from scipy.io import arff   # SciPy se instala con scikit-learn

CARPETA = Path(__file__).parent

def cargar():
    cache = CARPETA / "mnist.npz"
    if not cache.exists():   # leer el ARFF es lento: solo la primera vez
        datos, meta = arff.loadarff(CARPETA / "dataset_554.arff")
        pixeles = meta.names()[:-1]   # la última columna es la clase
        X = np.array([datos[p] for p in pixeles], dtype=np.float32).T
        y = datos["class"].astype(int)
        np.savez(cache, X=X, y=y)
    d = np.load(cache)
    X, y = d["X"] / 255.0, d["y"]
    return X[:60000], y[:60000], X[60000:], y[60000:]

if __name__ == "__main__":
    X_train, y_train, X_test, y_test = cargar()
    print(X_train.shape, y_train.shape, X_test.shape)