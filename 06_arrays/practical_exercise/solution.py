# TODO 1: crea una lista inicial con "lapiz", "cuaderno", "borrador" y "regla".
# Luego revisa el valor de inventory para ver el inventario inicial.
inventory = ["lapiz", "cuaderno", "borrador", "regla"]
print("inventory", inventory)

# TODO 2: obtiene el primer producto usando indice positivo.
# Luego revisa el valor de first_product para ver el resultado de usar inventory[0].
first_product = inventory[0]
print("first_product", first_product)

# TODO 3: obtiene el ultimo producto usando indice negativo.
# Luego revisa el valor de last_product para ver el resultado de usar inventory[-1].
last_product = inventory[-1]
print("last_product", last_product)

# TODO 4: obtiene los productos centrales usando slicing.
# Luego revisa el valor de middle_products para ver el resultado del slicing.
middle_products = inventory[1:3]
print("middle_products", middle_products)

# TODO 5: modifica "cuaderno" por "agenda".
# Luego revisa el valor de inventory para ver el cambio.
inventory[1] = "agenda"
print("inventory", inventory)

# TODO 6: agrega "mochila" al final usando append().
# Luego revisa el valor de inventory para ver el producto agregado al final.
inventory.append("mochila")
print("inventory", inventory)

# TODO 7: inserta "plumon" en la posicion 2 usando insert().
# Luego revisa el valor de inventory para ver el producto insertado.
inventory.insert(2, "plumon")
print("inventory", inventory)

# TODO 8: agrega "colores" y "tijera" usando extend().
# Luego revisa el valor de inventory para ver los productos agregados.
inventory.extend(["colores", "tijera"])
print("inventory", inventory)

# TODO 9: elimina "borrador" usando remove().
# Luego revisa el valor de inventory para ver el inventario actualizado.
inventory.remove("borrador")
print("inventory", inventory)

# TODO 10: vende el primer producto usando pop(0) y guardalo en sold_product.
# Luego revisa el valor de sold_product para ver que producto se vendio.
# Luego revisa tambien inventory para ver como quedo despues de usar pop(0).
sold_product = inventory.pop(0)
print("sold_product", sold_product)
print("inventory", inventory)

# TODO 11: comprueba si "regla" existe en el inventario.
# Luego revisa el valor de has_rule para ver el resultado de usar in.
has_rule = "regla" in inventory
print("has_rule", has_rule)

# TODO 12: obtiene el indice de "regla".
# Luego revisa el valor de rule_index para ver el resultado de usar index().
rule_index = inventory.index("regla")
print("rule_index", rule_index)

# TODO 13: obtiene la cantidad de productos.
# Luego revisa el valor de product_count para ver el resultado de usar len().
product_count = len(inventory)
print("product_count", product_count)

# TODO 14: obtiene los primeros tres productos usando slicing.
# Luego revisa el valor de first_three para ver el resultado del slicing.
first_three = inventory[:3]
print("first_three", first_three)

# TODO 15: obtiene los ultimos dos productos usando slicing.
# Luego revisa el valor de last_two para ver el resultado del slicing.
last_two = inventory[-2:]
print("last_two", last_two)

# TODO 16: recorre inventory con enumerate(..., start=1).
# Dentro del for, crea una variable llamada numbered_product con el texto:
# "1. agenda", "2. plumon", etc.
# Luego revisa el valor de numbered_product en cada vuelta para ver como cambia.
for number, product in enumerate(inventory, start=1):
    numbered_product = f"{number}. {product}"
    print("numbered_product", numbered_product)
