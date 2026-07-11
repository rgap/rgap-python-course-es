# La sobrescripcion de nombres ocurre cuando una variable local en un funcion tiene el mismo nombre que una variable global.
# En este caso, la variable local sobreescribe o reemplaza la variable global dentro de la funcion.

x = "x es global."  # Variable global.

def shadowing_example():
    x = "x"  # Variable local, que sobreescribe la variable global dentro de esta funcion.
    print(x)  # Salida 'local x' porque la variable local toma prioridad.

shadowing_example()
print(x)  # Salida 'x' porque la variable global no se afecta fuera de la funcion.
