# La nube de variables locales existe dentro de las funciones o metodos.
# Las variables definidas dentro de una funcion son parte del espacio de nombres local.
# Esta nube se crea cuando se llama a la funcion y se destruye cuando la funcion termina.

def my_local_function():
    local_var = "variable local"  # Una variable local dentro de la funcion.
    
    # Usar `dir()` dentro de la funcion lista todas las nombres locales.
    print(dir())  # Mostrar los nombres locales de esta funcion.

my_local_function()
