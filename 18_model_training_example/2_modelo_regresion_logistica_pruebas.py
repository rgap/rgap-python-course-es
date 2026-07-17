"""Entrenamiento y prueba de una regresion logistica."""

import csv

from sklearn.linear_model import LogisticRegression


# 1. Leer los datos del archivo CSV.
with open("clientes.csv", encoding="utf-8", newline="") as archivo:
    clientes = list(csv.DictReader(archivo))

# 2. Separar los datos de entrada (X) del resultado que se desea aprender (y).
ENTRADAS = [
    "clicks",
    "minutos_sitio",
]
SALIDA = "compra"

X = [
    [float(cliente[entrada]) for entrada in ENTRADAS]
    for cliente in clientes
]
y = [int(cliente[SALIDA]) for cliente in clientes]

# 3. Crear y entrenar el modelo con todos los clientes.
modelo = LogisticRegression(max_iter=4000)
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

# 5. Probar el modelo con la entrada de un usuario simulado.
usuario_simulado = [[15, 3]]

prediccion = modelo.predict(usuario_simulado)[0]
probabilidad_compra = modelo.predict_proba(usuario_simulado)[0][1]

print("\nPrueba con un usuario simulado:")
print("clicks:", usuario_simulado[0][0])
print("minutos_sitio:", usuario_simulado[0][1])
print(f"Probabilidad de compra: {probabilidad_compra:.2%}")
print(f"Prediccion: {prediccion}")
