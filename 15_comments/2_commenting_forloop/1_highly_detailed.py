# Ejemplo 1: Extremadamente Detallado (Establecer la Obviedad)

# Crea una lista vacia para almacenar las raices cuadradas
squares = []
# Itera a traves de los numeros del 0 al 9
for x in range(10):
    # Calcula la raiz cuadrada de x
    square = x**2
    # Agrega el cuadrado a la lista
    squares.append(square)

# Imprime la lista de cuadrados
print(squares)  # Deberia ser [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
