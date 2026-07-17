"""Entrenamiento, prueba y grafica de una regresion logistica."""

import csv

import matplotlib.pyplot as plt
import numpy as np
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

# 6. Separar los clientes para dibujarlos segun su resultado real.
clicks_no_compra = [entrada[0] for entrada, compra in zip(X, y) if compra == 0]
minutos_no_compra = [entrada[1] for entrada, compra in zip(X, y) if compra == 0]

clicks_compra = [entrada[0] for entrada, compra in zip(X, y) if compra == 1]
minutos_compra = [entrada[1] for entrada, compra in zip(X, y) if compra == 1]

# 7. Calcular la frontera donde la probabilidad de compra es 50 %.
w_clicks, w_minutos = modelo.coef_[0]

clicks_frontera = np.linspace(0, 16, 100)
minutos_frontera = -(w_clicks * clicks_frontera + b) / w_minutos

# 8. Crear la grafica.
plt.figure(figsize=(9, 6))

plt.scatter(
    clicks_no_compra,
    minutos_no_compra,
    color="tab:blue",
    marker="o",
    label="No compra (0)",
)
plt.scatter(
    clicks_compra,
    minutos_compra,
    color="tab:orange",
    marker="^",
    label="Compra (1)",
)
plt.plot(
    clicks_frontera,
    minutos_frontera,
    color="tab:red",
    linestyle="--",
    label="Frontera de decision",
)
plt.scatter(
    usuario_simulado[0][0],
    usuario_simulado[0][1],
    color="black",
    marker="*",
    s=220,
    label="Usuario simulado",
)

plt.annotate(
    f"Prediccion: {prediccion} ({probabilidad_compra:.1%})",
    (usuario_simulado[0][0], usuario_simulado[0][1]),
    xytext=(-135, 15),
    textcoords="offset points",
)

plt.title("Prediccion de compra con regresion logistica")
plt.xlabel("Cantidad de clicks")
plt.ylabel("Minutos en el sitio")
plt.xlim(0, 16)
plt.ylim(0, 26)
plt.grid(alpha=0.25)
plt.legend()
plt.tight_layout()

plt.savefig("grafica_modelo.png", dpi=150)
print("Grafica guardada en grafica_modelo.png")
plt.show()
