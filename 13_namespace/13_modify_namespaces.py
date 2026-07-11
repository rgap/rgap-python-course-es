# Puede acceder y modificar las variables en el espacio de nombres global y local.
# usando las funciones `globals()` y `locals()`, que devuelven diccionarios representando estos espacios de nombres.

x = "variable global"  # Variable global.

def modify_namespaces():
    local_var = "variable local"  # Variable local.
    
    # Acceso y impresion del espacio de nombres globales.
    print("Namespace global antes de la modificacion:", globals())
    
    # Modificar una variable global a traves del diccionario `globals()`.
    globals()['x'] = "Variable global modificada"
    
    # Acceder y imprimir el espacio de nombres locales.
    print("Espacio de nombres locales antes de la modificacion:", locals())
    
    # Modificar la variable local a traves del diccionario locals() (este cambio no es persistente).
    locals()['local_var'] = "Variable local modificada"
    
    print("La variable local despues de intentar modificarla:", local_var)  # La variable local permanece inmutable.

modify_namespaces()

# La variable global 'x' ha sido modificada.
print("Variable global despues de la modificacion:", x)
