# Python resuelve los nombres de variables siguiendo la regla LEGB, que significa:
# **Local**: Python busca primero en el espacio de nombres locales (en la funcion actual).
# **Enclosing**: Si no se encuentra localmente, verifica el espacio de nombres de cualquier funcion encadenada.
# **Global**: Si la variable no se encuentra en los espacios de nombres locales o encadenados, Python busca en el espacio global (en el nivel del modulo).
# Finalmente, Python busca en la nube de funciones integradas, como `print()` y `len()`.

x = "x es global."  # Variable global.

def outer_function():
    x = "Contorno de x"  # Variable encapsulada (funcion externa).

    def inner_function():
        x = "x"  # (1) Variable local (funcion interna)
        print(x)  # Imprime la variable local: 'local x' porque se presta (Local).

    inner_function()  # Llama a la funcion inner_function, que utiliza su variable local 'x'.
    print(x)  # Imprime 'enclosing x' desde el escenario externo.

outer_function()  # Llama a la funcion outer_function, que imprime la variable 'x' del escenario externo.
print(x)  # Imprime la variable global 'x': 'global x', ya que esta fuera de cualquier funcion.
