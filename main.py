import random
import tkinter as tk

""" Variables globales para el juego"""

random_number = 0
min_limit = 0
max_limit = 0
attemps = 0


def start_game():
    """Aca se empieza un nuevo juego y no muestra la seleccion de nivel"""

    global random_number
    global min_limit
    global max_limit

    attemps = 0

    label_select.pack_forget()
    frame_button_level.pack_forget()

    label_instructions.pack(pady=50)
    entry_guess.pack(pady=5)
    button_guess.pack(pady=5)
    label_hint.pack(pady=10)
    label_attemps.pack(pady=5)

    random_number= random.randint(min_limit, max_limit)
    label_instructions.config(text=f"Adivina el numero aleatorio entre {min_limit} y {max_limit}")

    label_hint.config(text="")
    label_attemps.config(text="Intentos: 0")
    button_guess.config(state=tk.NORMAL)


def select_level(min_value, max_value):
    global min_limit
    global max_limit
    min_limit = min_value
    max_limit = max_value
    start_game()

def verify_guess():
    global attemps


    try:
        number_int = int(entry_guess.get())

        if number_int>max_limit or number_int<min_limit:
            label_hint.config(text=(f"Por favor, ingresa un numero entre {min_limit} y {max_limit}."))
            return
        
        attemps += 1
        label_attemps.config(text=f"Intentos: {attemps}")

        if number_int<random_number:
            label_hint.config(text="El numero que elegiste es más pequeño")
        elif number_int>random_number:
            label_hint.config(text="El numero que elegiste es más grande")
        else:
            label_hint.config(text=f"Felicidades, ganaste! El numero era {random_number}.")
            button_guess.config(state=tk.DISABLED)
            button_retry.pack(pady=10)

    except ValueError:
        label_hint.config(text="Solo se pueden ingresar numeros. Por favor, vuelve a intentarlo")



def retry_game():
    """Reiniciar el juego cuando haya ganado"""

    global attemps
    attemps=0

    label_instructions.pack_forget()
    entry_guess.pack_forget()
    button_guess.pack_forget()
    label_hint.pack_forget()
    label_attemps.pack_forget()
    button_retry.pack_forget()
    

    label_select.pack(pady=10)
    frame_button_level.pack(pady=5)

ventana = tk.Tk()
ventana.title("GGP")
ventana.geometry("800x600")


label_select = tk.Label(ventana, text="Selecciona un nivel de dificultad:", font=("Arial", 12))
label_select.pack(pady=10)

frame_button_level = tk.Frame(ventana)
frame_button_level.pack(pady=5)

button_easy=tk.Button(frame_button_level, text="Facil (1-50)", command=lambda: select_level(1, 50))
button_easy.pack(side=tk.LEFT, padx=5)

button_normal=tk.Button(frame_button_level, text="Intermedio (1-100)", command=lambda:select_level(1, 100))
button_normal.pack(side=tk.LEFT, padx=5)

button_hard=tk.Button(frame_button_level, text="Dificil (1-200)", command=lambda:select_level(1, 200))
button_hard.pack(side=tk.LEFT, padx=5)

label_instructions = tk.Label(ventana, text="", font=("Arial", 12))
entry_guess = tk.Entry(ventana)
button_guess = tk.Button(ventana, text="Adivinar", command=verify_guess)
label_hint = tk.Label(ventana, text="", font=("Arial", 10))
label_attemps = tk.Label(ventana, text="", font=("Arial", 10))
button_retry = tk.Button(ventana, text="Jugar de nuevo", command=retry_game)

ventana.mainloop()

