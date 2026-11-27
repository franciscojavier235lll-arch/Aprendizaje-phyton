edad = int(input("ingrese edad "))
if edad >= 0 and edad <= 11:
    print("Niño")
elif edad >= 12 and edad <= 17:
    print("Adolescente")
elif edad >= 18 and edad <= 59:
    print("Adulto")
elif edad >= 60:
    print("Adulto mayor")
else:
    print("Edad no válida")
