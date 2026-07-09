# TODO 1: crea una lista de numeros del 1 al 10.
numbers = list(range(1, 11))

# TODO 2: crea una lista con los cuadrados de numbers usando list comprehension.
squares = [n ** 2 for n in numbers]

# TODO 3: crea una lista solo con los numeros pares.
evens = [n for n in numbers if n % 2 == 0]

# TODO 4: crea una lista solo con los numeros mayores que 5.
greater_than_five = [n for n in numbers if n > 5]

# TODO 5: crea una lista de etiquetas "Par" o "Impar".
labels = ["Par" if n % 2 == 0 else "Impar" for n in numbers]

# TODO 6: crea una lista donde los pares se dupliquen y los impares se conviertan en 0.
modified_numbers = [n * 2 if n % 2 == 0 else 0 for n in numbers]

# TODO 7: crea una lista de nombres.
names = ["Ana", "Luis", "Carlos", "María", "Pedro"]

# TODO 8: crea una lista con los nombres en mayusculas.
uppercase_names = [name.upper() for name in names]

# TODO 9: crea una lista solo con los nombres que tengan mas de 4 caracteres.
long_names = [name for name in names if len(name) > 4]

# TODO 10: crea una lista de numeros pequeños y una lista de letras.
small_numbers = [1, 2, 3]
letters = ["a", "b", "c"]

# TODO 11: crea pares (numero, letra) combinando small_numbers y letters con varios for.
number_letter_pairs = [(number, letter) for number in small_numbers for letter in letters]

# TODO 12: crea una lista de numeros y una lista de vocales.
more_numbers = [1, 2, 3, 4, 5]
vowels = ["a", "e", "i", "o", "u"]

# TODO 13: crea pares solo con numeros pares y vocales "a" y "e".
filtered_pairs = [(number, vowel) for number in more_numbers
                  for vowel in vowels
                  if number % 2 == 0 and vowel in ["a", "e"]]

# TODO 14: muestra numbers.
print(numbers)

# TODO 15: muestra squares.
print(squares)

# TODO 16: muestra evens.
print(evens)

# TODO 17: muestra greater_than_five.
print(greater_than_five)

# TODO 18: muestra labels.
print(labels)

# TODO 19: muestra modified_numbers.
print(modified_numbers)

# TODO 20: muestra uppercase_names.
print(uppercase_names)

# TODO 21: muestra long_names.
print(long_names)

# TODO 22: muestra number_letter_pairs.
print(number_letter_pairs)

# TODO 23: muestra filtered_pairs.
print(filtered_pairs)