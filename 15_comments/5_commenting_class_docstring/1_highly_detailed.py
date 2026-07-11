# Ejemplo 1: muy detallado (indicando lo obvio)


class Calculator:
    """
    Clase calculadora simple que puede realizar operaciones aritmeticas basicas.

    Attributes:
    None

    Methods:
    add(a, b):
        Suma dos numeros y devuelve el resultado.
    subtract(a, b):
        Resta el segundo numero del primero y devuelve el resultado.
    """

    def add(self, a, b):
        """
        Suma dos numeros.

        Parameters:
        a (int or float): El primer numero a sumar.
        b (int or float): El segundo numero a sumar.

        Returns:
        int or float: La suma de 'a' y 'b'.
        """
        return a + b

    def subtract(self, a, b):
        """
        Resta el segundo numero del primero.

        Parameters:
        a (int or float): El numero al que se le resta.
        b (int or float): El numero que se resta.

        Returns:
        int or float: El resultado de 'a' menos 'b'.
        """
        return a - b


# Ejemplo de uso
calc = Calculator()
print(calc.add(5, 3))  # Debe imprimir 8
