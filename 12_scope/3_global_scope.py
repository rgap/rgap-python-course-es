# La version de Python: El alcance global y la accesibilidad de las variables han sido soportados desde la version 1.0 (enero de 1994).

# Ambito global en Python
# Las variables definidas en el nivel superior del script o modulo estan en el ambito global.
# Las variables globales pueden ser accedidas desde cualquier parte del codigo.

# Ejemplo de una variable global
global_var = "Soy una variable global"


def print_global():
    # Accediendo a la variable global dentro de un funcion
    print(global_var)


print_global()  # Salida: Soy una variable global


# Modificando una variable global dentro de una funcion
def modify_global():
    global global_var  # Declarar la intencion de modificar la variable global
    global_var = "He sido modificado!"


modify_global()
print(global_var)  # Salida: He sido modificado

# Nota: Las variables globales estan disponibles en toda la funcion.
# Sin embargo, modificar las variables globales dentro de funciones requiere el uso del termino `global`.
# Un exceso de uso de variables globales puede llevar a codigo dificil de mantener y depurar.
