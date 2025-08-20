import random

print("Por favor, elige un nivel para jugar: ")
print("1. Fácil (1-50)")
print("2. Intermedio (1-100)")
print("3. Dificil (1-200)")





while True:
    try:
        nivel=int(input("Elija una opcion: "))
        if nivel<1 or nivel>3:
            print("Elija una opcion valida. ")
            continue
        if nivel == 1:
            limite_menor = 1
            limite_maximo= 50
        elif nivel == 2:
            limite_menor = 1
            limite_maximo= 100
        elif nivel == 3:
            limite_menor = 1
            limite_maximo= 200
        break
    except:
        print("No ingresaste una opcion valida, por favor, vuelve a intentarlo")

random_number=random.randint(limite_menor,limite_maximo)
intentos=0


while True:
    try:
        number_int=int(input((f"Adivina el numero aleatorio entre {limite_menor} y {limite_maximo}!: ")))

        if number_int>limite_maximo or number_int<limite_menor:
            print(f"Por favor, ingresa un numero entre {limite_menor} y {limite_maximo}.")
            continue

        intentos += 1
        
        if number_int<random_number:
            print("El numero que elegiste es más pequeño")
        elif number_int>random_number:
            print("El numero que elegiste es mas alto")
        else:
            print("Enhorabuena, ganaste!. El numero que adivinaste es el: "+ str(random_number) + ", gracias por jugar!")
            print(f"Solo te tomo... {intentos} intentos!")
            input
            break
    except:
        print("No ingresaste una opcion valida, por favor, vuelve a intentarlo")