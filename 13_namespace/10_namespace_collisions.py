# Colisiones de nombres de espacio se producen cuando una variable en un ambito especifico tiene el mismo nombre que una variable en otro ambito.
# Python resuelve estas colisiones basandose en la regla LEGB (Local, Enclosing, Global, Built-in).

x = "x es global."  # Variable global.

def outer_function():
    x = "Contorno de x"  # Variable encerrada (encubre a la variable global dentro de este funcion).

    def inner_function():
        x = "x"  # Variable local (encubre a la variable encerrada).
        print("Funcion interna:", x)  # Imprime el "x" local: "x local".

    inner_function()
    print("Funcion externa:", x)  # Imprime el "x" encubierto: "x encubierto".

outer_function()
print("Escopo global:", x)  # Imprime el "x" global: "global x".
