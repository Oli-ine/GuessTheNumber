#引入库创建窗口
import tkinter as tk
import random

BG = "#f5f5f5"
ACCENT = "#2D2D2D"
BTN_PRIMARY = "#2D2D2D"
BTN_TEXT = "#FFFFFF"
BTN_RESTART = "#E0E0E0"

secret_number = random.randint(1, 100)
attempts = 0

window = tk.Tk()
window.title("Guess the Number Game")
window.geometry("500x400")
window.minsize(400, 300)
window.config(bg=BG)
window.columnconfigure(0, weight=1)

# 标题
title_label = tk.Label(window, text="Welcome to Guess the Number Game!", font=("Arial", 20, "bold"), bg=BG, fg=ACCENT)
title_label.pack(pady=40)

# 提示文字
label_hint = tk.Label(window, text="I have selected a number between 1 and 100. Can you guess it?")
label_hint.pack()

# 输入框
entry_guess = tk.Entry(window, font=("Arial", 14), width=10, bg="white", fg=ACCENT, relief="flat", bd=2)
entry_guess.pack(pady=10)

# 结果显示
label_result = tk.Label(window, text="", font=("Arial", 14))
label_result.pack(pady=10)

# 按钮的功能
def check_guess():
    global attempts
    guess_text = entry_guess.get()

    if not guess_text.isdigit():
        label_result.config(text="Please enter a valid number.", fg="red")
        return

    guess = int(guess_text)
    if guess < 1 or guess > 100:
        label_result.config(text="Please enter a number between 1 and 100.", fg="red")
        return

    attempts += 1
    if guess < secret_number:
        label_result.config(text="Too low! Try again.", fg="blue")
    elif guess > secret_number:
        label_result.config(text="Too high! Try again.", fg="blue")
    else:
        label_result.config(text=f"Congratulations! You've guessed the number in {attempts} attempts!", fg="green")
        button_guess.forget()
        button_reset.pack(pady=10)

#从头开始
def reset_game():
    global secret_number, attempts
    secret_number = random.randint(1, 100)
    attempts = 0
    entry_guess.delete(0, tk.END)
    label_result.config(text="", fg="blue")
    button_guess.pack_forget()
    button_guess.pack(pady=10)
    button_reset.pack_forget()



# 按钮
button_guess = tk.Button(window, text="Guess", command=check_guess, bg=BTN_PRIMARY, fg=BTN_TEXT, font=("Arial", 14), relief="flat", bd=0, padx=20, pady=10)
button_guess.pack()

button_reset = tk.Button(window, text="Reset Game", command=reset_game, bg=BTN_RESTART, fg=ACCENT, font=("Arial", 14), relief="flat", bd=0, padx=20, pady=10)
#button_reset.pack()

# 回车键也触发猜测
def handle_enter(event):
    if button_guess.winfo_ismapped():
        check_guess()
    else:
        reset_game()
window.bind('<Return>', handle_enter)



# 保持窗口开启
window.mainloop()
