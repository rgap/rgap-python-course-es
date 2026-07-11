# Python proporciona dos funciones utiles, `globals()` y `locals()`,
# que devuelven un diccionario de los nombres de variables globales y locales actuales, respectivamente.

x = "variable global"  # Variable global.

def scope_resolution():
    local_var = "variable local"  # Variable local.

    # La funcion `globals()` devuelve el espacio de nombres globales como un diccionario.
    print("Espacio de nombres global:", globals())

    print()

    # La funcion `locals()` devuelve el espacio de nombres locales del funcion actual como un diccionario.
    print("Espacio de nombres local:", locals())

scope_resolution()

# globals() tambien puede usarse fuera de funciones para inspeccionar el espacio de nombres global.
print()
print("Namespace global fuera de la funcion:", globals())
