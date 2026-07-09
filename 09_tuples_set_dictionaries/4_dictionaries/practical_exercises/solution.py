# TODO 1: crea un diccionario product con name="lapiz", price=2.5 y stock=30.
product = {"name": "lapiz", "price": 2.5, "stock": 30}
print("product", product)

# TODO 2: obtiene name con [] y category con get(), usando "sin categoria" por defecto.
product_name = product["name"]
product_category = product.get("category", "sin categoria")
print("product_name", product_name)
print("product_category", product_category)

# TODO 3: agrega category="utiles" y actualiza price=3.0, stock=25 con update().
product["category"] = "utiles"
product.update({"price": 3.0, "stock": 25})
print("product", product)

# TODO 4: elimina category con pop() y comprueba si existe stock.
removed_category = product.pop("category")
has_stock = "stock" in product
print("removed_category", removed_category)
print("has_stock", has_stock)

# TODO 5: obtiene claves, valores y pares de product como listas.
product_keys = list(product.keys())
product_values = list(product.values())
product_items = list(product.items())
print("product_keys", product_keys)
print("product_values", product_values)
print("product_items", product_items)

# TODO 6: recorre product.items() y guarda textos como "name: lapiz" en formatted_fields.
formatted_fields = []

for key, value in product.items():
    field_summary = "{}: {}".format(key, value)
    formatted_fields.append(field_summary)

print("formatted_fields", formatted_fields)

# TODO 7: crea prices y luego prices_with_tax con una dict comprehension.
# Usa lapiz=2.5, cuaderno=8.0 y regla=3.0. El impuesto es price * 1.18.
prices = {"lapiz": 2.5, "cuaderno": 8.0, "regla": 3.0}
prices_with_tax = {
    product_name: round(price * 1.18, 2)
    for product_name, price in prices.items()
}
print("prices", prices)
print("prices_with_tax", prices_with_tax)

# TODO 8: crea store como diccionario anidado y obtiene el stock de lapiz.
# store debe tener inventory con lapiz: stock=30, price=2.5.
store = {
    "inventory": {
        "lapiz": {"stock": 30, "price": 2.5},
    },
}
lapiz_stock = store["inventory"]["lapiz"]["stock"]
print("store", store)
print("lapiz_stock", lapiz_stock)

# TODO 9: cambia el stock de lapiz a 40 dentro de store.
store["inventory"]["lapiz"]["stock"] = 40
updated_lapiz_stock = store["inventory"]["lapiz"]["stock"]
print("updated_lapiz_stock", updated_lapiz_stock)
print("store", store)

# TODO 10: combina base_product y product_details usando **.
base_product = {"name": "cuaderno", "price": 8.0}
product_details = {"stock": 12}
merged_product = {**base_product, **product_details}
print("base_product", base_product)
print("product_details", product_details)
print("merged_product", merged_product)

# TODO 11: invierte codes usando una dict comprehension.
codes = {"LPZ": "lapiz", "CDR": "cuaderno"}
inverted_codes = {value: key for key, value in codes.items()}
print("codes", codes)
print("inverted_codes", inverted_codes)

# TODO 12: crea product_from_zip con dict(zip(keys, values)).
keys = ["name", "price", "stock"]
values = ["mochila", 45.0, 5]
product_from_zip = dict(zip(keys, values))
print("keys", keys)
print("values", values)
print("product_from_zip", product_from_zip)
