# La version de Python: El alcance bloque en Python no es tan estricto como en algunas otras lenguajes, pero se ha mejorado con la introduccion de las comprensiones en Python 3.0 (diciembre de 2008).

# Alcance Bloque en Python
# Python no impone una restriccion bloquear el alcance para las sentencias if, for y while como lo hacen otras lenguajes.
# Sin embargo, las variables creadas dentro de estos bloques son todavia accesibles despues del final del bloque.

# Ejemplo con un bucle for
for i in range(5):
    block_var = i
    print('Inside block:', block_var)

print('Outside block:', block_var)  # Salida: {Outside} block: 4

# Nota: Como las lenguajes como JavaScript, donde las variables declaradas dentro de un bloque (por ejemplo, dentro de una declaracion if o bucle) no son accesibles fuera del bloque, las variables definidas en bloques en Python estan disponibles fuera del bloque.
# Este puede llevar a comportamientos inesperados, por lo que es importante manejar los nombres de las variables cuidadosamente.
