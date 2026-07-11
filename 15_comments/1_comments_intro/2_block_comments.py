"""Este modulo calcula el factoriel de un numero dado."""


def factorial(n):
    if n == 0:
        return 1  # El factoriel de 0 se define como 1
    else:
        # Llamada recursiva para calcular el factoriel
        return n * factorial(n - 1)


# Imprime el factoriel de 5, que deberia ser 120
print(factorial(5))
