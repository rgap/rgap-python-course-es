# TODO 1: solicita la edad. input() devuelve un str.
age_text = input("Edad: ")

# TODO 2: convierte age_text de str a int.
age = int(age_text)

# TODO 3: solicita la estatura. input() devuelve un str.
height_text = input("Estatura en metros: ")

# TODO 4: convierte height_text de str a float.
height = float(height_text)

# TODO 5: crea un puntaje int con el valor 15.
score = 15

# TODO 6: crea una bonificación float con el valor 2.5.
bonus = 2.5

# TODO 7: suma score y bonus. Python realizará una conversión implícita.
final_score = score + bonus

# TODO 8: convierte age a str y crea el mensaje "Edad: 20".
age_message = "Edad: " + str(age)

# TODO 9: crea una lista con "Python" y "Git".
course_list = ["Python", "Git"]

# TODO 10: convierte course_list a tuple.
course_tuple = tuple(course_list)

# TODO 11: muestra el valor y el tipo de age.
print("Edad convertida:", age, "| Tipo:", type(age))

# TODO 12: muestra el valor y el tipo de height.
print("Estatura convertida:", height, "| Tipo:", type(height))

# TODO 13: muestra el valor y el tipo de final_score.
print("Puntaje final:", final_score, "| Tipo:", type(final_score))

# TODO 14: muestra el valor y el tipo de age_message.
print("Mensaje:", age_message, "| Tipo:", type(age_message))

# TODO 15: muestra el valor y el tipo de course_tuple.
print("Cursos:", course_tuple, "| Tipo:", type(course_tuple))

