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
    print("5. potencia")
    print("6. radicacion")
    print("7. salir")
    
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
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de potencia:" ,num1 ** num2)

    elif opcion == "6":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de radicar:" , num1 **(1/num2 ))
          
    elif opcion == "7":
        print("¡Gracias por usar mi calculadora!")
        break
                
    else:
        print("Opcion incorrecta.Intenta nuevamente.")


        
print("================================================")
print("          ¡HASTA  PRONTO!")
print("================================================")
