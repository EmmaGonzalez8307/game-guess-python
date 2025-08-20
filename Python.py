import random


random_number=random.randint(0,100)

while True:
    try:
        number_int=int(input(("Adivina el numero aleatorio entre 0 a 100!: ")))

        if number_int>100 or number_int<0:
            print("Por favor, ingresa un numero entre 0 y 100.")
            continue

        if number_int<random_number:
            print("El numero que elegiste es más pequeño")
        elif number_int>random_number:
            print("El numero que elegiste es mas alto")
        else:
            print("Enhorabuena, ganaste!. El numero que adivinaste es el: "+ str(random_number) + ", gracias por jugar!")
            input
            break
    except:
        print("No ingresaste una opcion valida, por favor, vuelve a intentarlo")