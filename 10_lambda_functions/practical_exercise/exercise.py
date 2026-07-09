# TODO 1: crea una lambda sin parametros que devuelva "Reporte de productos".
get_title = lambda: "Reporte de productos"

# TODO 2: crea una lambda que calcule el cuadrado de un numero.
square = lambda x: x ** 2

# TODO 3: crea una lambda que calcule el subtotal usando precio y cantidad.
calculate_subtotal = lambda precio, cantidad: precio * cantidad

# TODO 4: crea una lambda que aplique 10% de descuento a un precio.
apply_discount = lambda precio: precio * 0.9

# TODO 5: crea una lambda que devuelva "Caro" si el precio es mayor o igual a 100.
# Si no, debe devolver "Economico".
classify_price = lambda precio: "Caro" if precio >= 100 else "Economico"

# TODO 6: crea una lista de precios.
prices = [50, 120, 250, 80, 100]

# TODO 7: crea una lambda que reciba una lista y devuelva solo precios mayores o iguales a 100.
get_high_prices = lambda lista: [p for p in lista if p >= 100]

# TODO 8: crea una lambda que reciba una lista y devuelva todos los precios con 10% de descuento.
get_discounted_prices = lambda lista: [p * 0.9 for p in lista]

# TODO 9: crea una lista de productos como tuplas (nombre, precio).
products = [("laptop", 2500), ("mouse", 50), ("teclado", 80), ("monitor", 650)]

# TODO 10: ordena products por precio usando sorted() y key=lambda.
sorted_products = sorted(products, key=lambda producto: producto[1])

# TODO 11: obtiene el producto mas caro usando max() y key=lambda.
most_expensive_product = max(products, key=lambda producto: producto[1])

# TODO 12: muestra el titulo.
print("Titulo:", get_title())

# TODO 13: muestra el cuadrado de 5.
print("Cuadrado de 5:", square(5))

# TODO 14: muestra el subtotal de precio 20 y cantidad 3.
print("Subtotal:", calculate_subtotal(20, 3))

# TODO 15: muestra el precio 100 con descuento.
print("Precio con descuento:", apply_discount(100))

# TODO 16: muestra la categoria del precio 120.
print("Categoria de precio:", classify_price(120))

# TODO 17: muestra los precios altos.
print("Precios altos:", get_high_prices(prices))

# TODO 18: muestra los precios con descuento.
print("Precios con descuento:", get_discounted_prices(prices))

# TODO 19: muestra los productos ordenados.
print("Productos ordenados:", sorted_products)

# TODO 20: muestra el producto mas caro.
print("Producto mas caro:", most_expensive_product)