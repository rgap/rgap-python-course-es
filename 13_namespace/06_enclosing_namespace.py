# La nube de encabezado existe cuando tenemos funciones anidadas.
# Refiere a la escala de un funcion externa que envuelve a una funcion interna.

def outer_function():
    outer_var = "variable externa"  # Una variable en la nube encabezada (externa).

    def inner_function():
        # Esta es una variable local dentro de la funcion interna, pero puede acceder a la variable externa.
        inner_var = "Variable local"
        print(dir())  # Las variables locales y las variables encadenadas (la variable `outer_var` se podra acceder aqui).

    inner_function()

outer_function()
