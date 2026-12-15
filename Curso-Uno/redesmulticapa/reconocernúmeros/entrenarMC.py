from mlp import entrenar, guardar
from pathlib import Path
from adaline.reconocimientonúmeros.datos import cargar

X_train, y_train, _, _ = cargar()
CARPETA = Path(__file__).parent
red = entrenar(X_train, y_train, epocas=100, alfa=0.01)
# W, b = entrenar(X_train, y_train, epocas=5, alfa=0.01)
guardar(CARPETA / "pesos.npz", red)
print("Pesos guardados en pesos.npz")
