def calculadora():
    print("=== CALCULADORA BÁSICA ===")
    print("Operaciones:")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. Division")
    print("0. Salir")

    while True:
        opcion = input("\nElige una operación (1-4) o 0 para salir: ")

        if opcion == "0":
            print("Hasta luego!")
            break

        if opcion not in ["1", "2", "3", "4"]:
            print("Opción no válida, intenta de nuevo.")
            continue

        try:
            num1 = float(input("Ingresa el primer número: "))
            num2 = float(input("Ingresa el segundo número: "))
        except ValueError:
            print("Debes ingresar números válidos.")
            continue

        if opcion == "1":
            resultado = num1 + num2
            print(f"Resultado: {num1} + {num2} = {resultado}")

        elif opcion == "2":
            resultado = num1 - num2
            print(f"Resultado: {num1} - {num2} = {resultado}")

        elif opcion == "3":
            resultado = num1 * num2
            print(f"Resultado: {num1} * {num2} = {resultado}")

        elif opcion == "4":
            if num2 == 0:
                print("No se puede dividir entre cero.")
            else:
                resultado = num1 / num2
                print(f"Resultado: {num1} / {num2} = {resultado}")

# Ejecutar calculadora
calculadora()