# La version de Python: El alcance de las variables ha sido soportado desde la version 1.0 (enero de 1994).

# Alcance de funciones en Python
# Las variables definidas dentro de una funcion estan en el ambito local y solo pueden ser accesibles dentro de esa funcion.


def my_function():
    local_var = "Soy una variable local"
    print(local_var)


my_function()  # Soy una variable local

# Intentar acceder a una variable local fuera de su funcion resultara en un error
# print(local_var)  # Esta linea comentada causara un error: NameError: name 'local_var' is not defined

# Nota: El alcance de funciones asegura que las variables definidas dentro de una funcion estan separadas del resto del codigo.
# Esta isolacion evita interacciones no intencionadas entre diferentes partes del programa.
# Las variables locales se destruyen una vez que termina la ejecucion de la funcion, liberando memoria.
