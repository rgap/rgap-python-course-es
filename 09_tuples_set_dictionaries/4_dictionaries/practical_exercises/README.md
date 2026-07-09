# Ejercicio practico: diccionarios

## Instrucciones

Completa `exercise.py`.

El objetivo es practicar lo basico de diccionarios sin hacerlo demasiado largo:
creacion, acceso, modificacion, eliminacion, metodos, iteracion,
comprehensions, diccionarios anidados, combinacion con `**`, inversion y `zip()`.

No necesitas usar `print()`. Despues de completar cada TODO, revisa el valor de
las variables.

Debes usar:

- diccionarios;
- `get()`;
- `update()`;
- `pop()`;
- `in`;
- `keys()`, `values()` e `items()`;
- dict comprehensions;
- diccionarios anidados;
- `**`;
- `zip()`.

## Valores esperados

```python
product  # {'name': 'lapiz', 'price': 3.0, 'stock': 25}
product_name  # 'lapiz'
product_category  # 'sin categoria'
removed_category  # 'utiles'
has_stock  # True
product_keys  # ['name', 'price', 'stock']
product_values  # ['lapiz', 3.0, 25]
product_items  # [('name', 'lapiz'), ('price', 3.0), ('stock', 25)]
formatted_fields  # ['name: lapiz', 'price: 3.0', 'stock: 25']
prices_with_tax  # {'lapiz': 2.95, 'cuaderno': 9.44, 'regla': 3.54}
lapiz_stock  # 30
updated_lapiz_stock  # 40
merged_product  # {'name': 'cuaderno', 'price': 8.0, 'stock': 12}
inverted_codes  # {'lapiz': 'LPZ', 'cuaderno': 'CDR'}
product_from_zip  # {'name': 'mochila', 'price': 45.0, 'stock': 5}
```
