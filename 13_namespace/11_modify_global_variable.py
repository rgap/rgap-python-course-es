# En Python, la palabra clave `global` permite modificar una variable global dentro de una funcion.
# Sin la palabra clave `global`, cualquier asignacion a una variable dentro de una funcion crea automaticamente una variable local.

x = "x es global."  # Variable global.

def modify_global():
    global x  # Declare que queremos modificar la 'x' global.
    x = "modifico la x global"  # Modifica la variable global.
    print(x)  # Imprime 'modificado la variable global x'.

modify_global()
print(x)  # Imprime 'modificado la variable global x', mostrando que la variable global ha sido cambiada.
