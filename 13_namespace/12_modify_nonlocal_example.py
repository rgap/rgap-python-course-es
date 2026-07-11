# El termino "nonlocal" permite modificar una variable en el ambito de la funcion externa (o del nivel superior),
# pero no afecta a las variables globales. Es util en funciones anidadas.

def outer_function():
    x = "`x` exterior"  # Variable en el ambito externo.

    def inner_function():
        nonlocal x  # Se refiere al 'x' en el ambito de la funcion encargada (funcion externa).
        x = "El 'x' modificado se extiende a la funcion externa."  # Modifica el 'x' del ambito externo.
        print("Internamente:", x)  # Imprime "x" modificado.

    inner_function()
    print("codigo\nfuncion\ncondicion\nbasico\nmodulo\nnumero\ndespues\nesta\n```\n\nThis text is a placeholder for the Python course translation. The placeholders represent different concepts in programming that are typically covered in basic Python courses, such as syntax, functions, conditions, basics, modules, numbers, and more.", x)  # Salida 'modificada por el valor externo x' porque la funcion interna cambio su valor.

outer_function()
