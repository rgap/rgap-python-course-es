# La version de Python: El alcance lexico (o ambito estatico) ha sido parte del lenguaje desde la version 1.0 (enero 1994).

# Alcance lexico en Python
# El alcance lexico significa que el alcance de una variable se determina por su ubicacion en el codigo fuente.
# En Python, las funciones crean un nuevo ambito, pero pueden acceder a variables desde su ambito contenedor.


def outer_function():
    outer_var = "Estoy afuera."

    def inner_function():
        # Las funciones internas pueden acceder a las variables de la funcion externa debido al alcance lexico.
        print(outer_var)

    inner_function()


outer_function()  # Salida: Estoy afuera.

# Intentar acceder a una variable de la funcion interna desde la externa resultara en un error.
# Imprimir(inner_var)  # Esta linea comentada causara un error de nombre: NameError: name 'inner_var' no esta definido

# Nota: El alcance lexical permite a las funciones internas acceder a variables de sus funciones encadenadas.
# Este concepto es fundamental para entender los cierres en Python, donde las funciones internas mantienen acceso a las variables de la funcion externa incluso despues que la funcion externa haya terminado su ejecucion.
