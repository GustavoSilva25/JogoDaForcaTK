import tkinter as tk
import random


categories = {
    "animal": ["cachorro", "gato", "elefante", "leão", "tigre"],
    "fruta": ["maçã", "banana", "laranja", "uva", "abacaxi"],
    "país": ["Brasil", "Argentina", "Estados Unidos", "França", "Japão"]
}

# lògica do jogo 

def random_words():
    category_name = random.choice(list(categories.keys()))
    word = random.choice(categories[category_name])
    return category_name, word


def display_word(word, guessed_letters: list):
    display = ""
    for letter in word.upper():
        if letter in guessed_letters:
            display += letter + " "
            print(display)
        elif letter == " ":
            display += " - "
        else:
            display += "_ "
    return display.upper()



def validated_input():
    while True:
        global attempts
        letter = input_letter.get().upper().strip()

        if len(letter) != 1 or not letter.isalpha():
            error_label.config(text="Por favor, digite apenas uma letra.")
        elif letter in guessed_letters:
            error_label.config(text="Você já tentou essa letra. Tente outra.")
        elif letter not in word.upper():
            attempts -= 1
            attempt_label.config(text=f"Tentativas restantes: {attempts}")
            error_label.config(text=f"A letra '{letter}' esta incorreta.")
            update_game()
        else:
            error_label.config(text="")
            guessed_letters.append(letter)
            update_game()
        print(guessed_letters)
        return letter


def update_game():
    global word, guessed_letters, attempts
    display_word_label.config(text=display_word(word, guessed_letters))
    letter_used_label.config(text=f"Letras usadas: {', '.join(guessed_letters)}")
    attempt_label.config(text=f"Tentativas restantes: {attempts}")
    input_letter.delete(0, tk.END)
    image_forca = tk.PhotoImage(file=f"assets/img0{attempts+1}.png")
    image_label.configure(image=image_forca)
    image_label.image = image_forca

    if is_game_over():
        error_label.config(text=f"Game Over! A palavra era: {word}")
        button_confirm.config(state=tk.DISABLED)
    elif is_game_won():
        congratulations_label.config(text="Parabéns! Você acertou a palavra!")
        button_confirm.config(state=tk.DISABLED)
        

def reset_game():
    global attempts, category, word, guessed_letters
    attempts = 4
    category, word = random_words()
    guessed_letters.clear()
    tip_label.config(text=f"Dica: {category}")
    error_label.config(text="")
    button_confirm.config(state=tk.NORMAL)
    display_word_label.config(text=display_word(word, guessed_letters))
    letter_used_label.config(text=f"Letras usadas: {', '.join(guessed_letters)}")
    image_forca = tk.PhotoImage(file=f"assets/img05.png")
    image_label.configure(image=image_forca)
    image_label.image = image_forca
    congratulations_label.config(text="")

def is_game_over():
    if attempts <= 0:
        return True
    return False

def is_game_won():
    for letter in word.upper():
        if letter not in guessed_letters and letter != " ":
            return False
    return True

# print(random_words())
# print(display_word("cachorro", ["a", "o", "r"]))
# exit()


attempts = 4
category, word = random_words()
guessed_letters = []

print(category, word)

# Criando a interface

root = tk.Tk()
root.geometry("920x570")
root.resizable(False, False)
root.title("JOGO DA FORCA")
root.configure(bg="#386BC6")


main_content_frame = tk.Frame(root, bg="#386BC6")
main_content_frame.pack(pady=20, padx=20,fill=tk.BOTH, expand=True)
main_content_frame.configure(bg="#77AAEE")

header_label = tk.Label(main_content_frame, text="JOGO DA FORCA", font=("Arial", 16, "bold"), bg="#214992", fg="white")
header_label.pack(pady=0, fill=tk.X)

congratulations_label = tk.Label(main_content_frame, text="", font=("Arial", 14, "bold"), bg="#77AAEE", fg="#4BAE37")
congratulations_label.pack(pady=10, fill=tk.X, padx=20)

content_left_frame = tk.Frame(main_content_frame, bg="#7BADF0")
content_left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

image_forca = tk.PhotoImage(file="assets/img05.png")
image_label = tk.Label(content_left_frame, image=image_forca, bg="#7BADF0")
image_label.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)


letter_used_label = tk.Label(content_left_frame, text=f"Letras usadas: {guessed_letters} ", font=("Arial", 12, "bold"), bg="#7BADF0", fg="#182D54")
letter_used_label.pack(pady=10, padx=20, anchor="w")

content_right_frame = tk.Frame(main_content_frame,bg="#7BADF0", width=root.winfo_width()//2 + 80)
content_right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)


#Exibição da palavra para adivinhar
display_word_label = tk.Label(content_right_frame, text=display_word(word, guessed_letters), font=("Arial", 30),fg="white", bg="#7BADF0")
display_word_label.pack(pady=20, fill=tk.X, padx=20)

line_frame = tk.Frame(content_right_frame, bg="white", height=2)
line_frame.pack(fill=tk.X, padx=20, pady=10)


text_letter_label = tk.Label(content_right_frame, text="Digite uma letra:", font=("Arial", 14, "bold"), bg="#7BADF0", fg="#182D54")
text_letter_label.pack(pady=10, padx=20, anchor="w")


input_user_frame = tk.Frame(content_right_frame, bg="#7BADF0")
input_user_frame.pack(pady=0, padx=20, anchor="w")

input_letter = tk.Entry(input_user_frame, font=("Arial", 14), width=30)
input_letter.pack(pady=5, padx=0, anchor="w", ipady=5,side=tk.LEFT)

button_confirm = tk.Button(input_user_frame, text="Tentar", font=("Arial", 16, "bold"), bg="#4BAE37", fg="white", command=validated_input)
button_confirm.pack(pady=10, padx=5, anchor="w", side=tk.RIGHT)

error_label = tk.Label(content_right_frame, text="", font=("Arial", 10,), bg="#7BADF0", fg="red")
error_label.pack(pady=0, padx=20, anchor="w")

attempt_label = tk.Label(content_right_frame, text=f"Tentativas restantes: {attempts}", font=("Arial", 14, "bold"), bg="#7BADF0", fg="#D66C3C")
attempt_label.pack(pady=10, padx=20, anchor="w")

tip_label = tk.Label(content_right_frame, text=f"Dica: {category}", font=("Arial", 12, "bold"), bg="#FEECAA", fg="black", anchor="w")
tip_label.pack(pady=10, padx=20, anchor="w", ipady=6, fill=tk.X)

button_reset = tk.Button(content_right_frame, text="Reiniciar", font=("Arial", 16, "bold"), bg="#C4312F", fg="white", command=reset_game)
button_reset.pack(pady=10, padx=20, anchor="w", fill=tk.X)

print(guessed_letters)
tk.mainloop()