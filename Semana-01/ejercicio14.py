numero1 = int(input("Ingrese el primer numero "))
numero2 = int(input("Ingrese el segundo numero "))
operador = input("Ingrese un operador (+,-,*,/) ")
if operador == "+":
    print(numero1 + numero2)
elif operador == "-":
    print(numero1 - numero2)
elif operador == "*":
    print(numero1 * numero2)
elif operador == "/":
    if numero2 == 0:
        print("No se pude realizar la división entre 0")
    else:
        print(numero1 / numero2)
else:
    print("No se reconoce el operador")
