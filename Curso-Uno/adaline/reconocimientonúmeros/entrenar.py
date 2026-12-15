from adaline.reconocimientonúmeros.adaline import entrenar, guardar
from datos import CARPETA, cargar

X_train, y_train, _, _ = cargar()
W, b = entrenar(X_train, y_train, epocas=200, alfa=0.001)
guardar(CARPETA / "pesos.npz", W, b)
print("Pesos guardados en pesos.npz")
