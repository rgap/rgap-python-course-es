# Los tipos `SimpleNamespace` de Python te permiten crear un objeto simple con atributos dinamicos.
# Esto se puede usar para simular una especie de espacio de nombres personalizado para organizar datos relacionados.

from types import SimpleNamespace

# Crea un espacio de nombres personalizado para almacenar datos relacionados.
custom_ns = SimpleNamespace()
custom_ns.name = "Alice"
custom_ns.age = 30

# Acceder y modificar los atributos en el espacio de nombres personalizado.
print("Nombre:", custom_ns.name)  # Devuelve "Alice".
print("Edad:", custom_ns.age)    # Devuelve 30.

# Modificar atributos dinamicamente.
custom_ns.age = 31
print("Actualiza Edad:", custom_ns.age)  # Devuelve 31.

# Agrega nuevas atributos dinamicamente.
custom_ns.occupation = "Ingeniero"
print("Cargo:", custom_ns.occupation)  # Devuelve 'Enginero'.
