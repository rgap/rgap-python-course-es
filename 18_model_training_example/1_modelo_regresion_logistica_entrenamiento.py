"""Ejemplo sencillo de entrenamiento con regresion logistica."""

import pandas as pd
from sklearn.linear_model import LogisticRegression


# 1. Leer los datos del archivo CSV.
clientes = pd.read_csv("clientes.csv")

# 2. Separar los datos de entrada (X) del resultado que se desea aprender (y).
ENTRADAS = [
    "clicks",
    "minutos_sitio",
]
SALIDA = "compra"

X = clientes[ENTRADAS]
y = clientes[SALIDA]

# 3. Crear y entrenar el modelo con todos los clientes.
modelo = LogisticRegression(max_iter=500)
modelo.fit(X, y)

# 4. Obtener el intercepto b y los pesos w que el modelo aprendio.
b = modelo.intercept_[0]
w = modelo.coef_[0]

print("Modelo entrenado con", len(clientes), "clientes")
print("\nVectores:")
print(f"x = ({', '.join(ENTRADAS)})")
print("w = (" + ", ".join(f"{peso:.4f}" for peso in w) + ")")
print(f"b = {b:.4f}")

# El producto w^T x mas el intercepto b produce el valor z.
ecuacion = f"z = w^T x + b = {w[0]:.4f} * {ENTRADAS[0]}"

for nombre, peso in zip(ENTRADAS[1:], w[1:]):
    signo = "+" if peso >= 0 else "-"
    ecuacion += f" {signo} {abs(peso):.4f} * {nombre}"

signo_b = "+" if b >= 0 else "-"
ecuacion += f" {signo_b} {abs(b):.4f}"

print("\nEcuacion encontrada:")
print(ecuacion)
print("y = h(x) = P(compra = 1 | x) = 1 / (1 + e^(-z))")
