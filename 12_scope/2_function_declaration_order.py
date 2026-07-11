# La version de Python: Las definiciones de funciones deben estar antes de su llamada.

# Orden de declaracion de funciones en Python
# Python requiere que las funciones se definaan antes de ser llamadas.


def greet():
    print("Hola, Mundo!")


greet()  # Salidas: Hola, Mundo!

# Intentar llamar a una funcion antes de que se defina resultara en un error.
# print(greet_before())  # Comentando esta linea hara que se lanza un Error de nombre: 'greet_before' no definido


def greet_before():
    return "Hola antes de la definicion!"


# Despues de definir la funcion, puede llamarse
print(greet_before())  # Salidas: Hola antes de la definicion!

# Nota: En Python, las definiciones de funciones deben aparecer antes de cualquier llamada a la funcion.
# Por eso se ejecuta el codigo linea por linea en Python y una funcion debe definirse antes de poder invocarse.
