print("========================================")
print("         MI CALCULADORA")
print("========================================")

while True:
    print("")
    print("¿Que operacion quieres hacer?")
    print("1. sumar")
    print("2. restar")
    print("3. multiplicar")
    print("4. dividir")
    print("5. salir")
    print("-------------------------------")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la suma es:" , num1 + num2)

    elif opcion == "2":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultudo de la resta es:" , num1 - num2)

    elif opcion == "3":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de multiplicar es:" , num1 * num2)

    elif opcion == "4":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de dividir es:" , num1 / num2)

    elif opcion == "5":
        print("Gracias por usar la calculadora")
        break

    else:
        print("Opción incorrecta. Intenta de nuevo.")



print("================================================")
print("          ¡HASTA  PRONTO!")
print("================================================")
