# La version de Python no permite la utilizacion de variables antes de su declaracion.

# El orden de declaracion de las variables en Python
# En Python, las variables deben declararse antes de ser usadas.


def example():
    # Comentando el siguiente linea causara un error porque 'a' se utiliza antes de que sea asignada.
    # imprime(a)  # Esta linea comentada provocara un error de localizacion no inicializada: 'a'

    a = 10
    print(a)  # Salida: 10


example()

# Nota: En Python, las variables deben ser declaradas antes de ser accedidas en un ambito.
# Intentar acceder a una variable antes de que se la defina resultara en un error de localizacion no inicializada.
