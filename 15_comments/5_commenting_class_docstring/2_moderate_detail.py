# Ejemplo 2: Detalle Medio (Concentrando en el proposito)


class Calculator:
    """Clase para operaciones basicas de aritmetica.
    
Metodos:
- add: Devuelve la suma de dos numeros.
- subtract: Devuelve la diferencia de dos numeros."""

    def add(self, a, b):
        """Agrega dos numeros.

Parametros:
a (int o float): Primera numero.
b (int o float): Segundo numero.

Devuelve:
int o float: Suma de 'a' y 'b'."""
        return a + b

    def subtract(self, a, b):
        """Resta 'b' de 'a'.

Parametros:
- a (int o float): Numero a restar.
- b (int o float): Numero que se restara.

Devuelve:
- int o float: Diferencia entre 'a' y 'b'."""
        return a - b


# Ejemplo de uso
calc = Calculator()
print(calc.add(5, 3))
