# TODO 1: crea un diccionario product con name="lapiz", price=2.5 y stock=30.
product = {"name": "lapiz", "price": 2.5, "stock": 30}

# TODO 2: obtiene name con [] y category con get(), usando "sin categoria" por defecto.
product_name = product["name"]
product_category = product.get("category", "sin categoria")

# TODO 3: agrega category="utiles" y actualiza price=3.0, stock=25 con update().
product.update({"category": "utiles", "price": 3.0, "stock": 25})
# TODO 4: elimina category con pop() y comprueba si existe stock.
removed_category = product.pop("category")
has_stock = "stock" in product

# TODO 5: obtiene claves, valores y pares de product como listas.
product_keys = list(product.keys())
product_values = list(product.values())
product_items = list(product.items())

# TODO 6: recorre product.items() y guarda textos como "name: lapiz" en formatted_fields.
formatted_fields = [f"{k}: {v}" for k, v in product.items()]


# TODO 7: crea prices y luego prices_with_tax con una dict comprehension.
# Usa lapiz=2.5, cuaderno=8.0 y regla=3.0. El impuesto es price * 1.18.
prices = {"lapiz": 2.5, "cuaderno": 8.0, "regla": 3.0}
prices_with_tax = {k: v * 1.18 for k, v in prices.items()}

# TODO 8: crea store como diccionario anidado y obtiene el stock de lapiz.
# store debe tener inventory con lapiz: stock=30, price=2.5.
store = {
    "inventory": {
        "lapiz": {
            "stock": 30,
            "price": 2.5
        }
    }
}
lapiz_stock = store["inventory"]["lapiz"]["stock"]

# TODO 9: cambia el stock de lapiz a 40 dentro de store.
store["inventory"]["lapiz"]["stock"] = 40
updated_lapiz_stock = store["inventory"]["lapiz"]["stock"]

# TODO 10: combina base_product y product_details usando **.
base_product = {"id": 1, "name": "lapiz"}
product_details = {"price": 2.5, "stock": 30}
merged_product = {**base_product, **product_details}

# TODO 11: invierte codes usando una dict comprehension.
codes = {"A": 1, "B": 2, "C": 3}
inverted_codes = {v: k for k, v in codes.items()}

# TODO 12: crea product_from_zip con dict(zip(keys, values)).
keys = ["name", "price", "stock"]
values = ["lapiz", 2.5, 30]
product_from_zip = dict(zip(keys, values))
