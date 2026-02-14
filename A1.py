import tkinter as tk
import random
import string
def generate_password():
    length = int(entry_length.get())   
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""
    for i in range(length):
        password += random.choice(characters)
    label_result.config(text=password)
window = tk.Tk()
window.title("Random Password Generator")
window.geometry("400x300")
label_title = tk.Label(window, text="Random Password Generator", font=("Arial", 16))
label_title.pack(pady=10)
label_length = tk.Label(window, text="Enter Password Length:")
label_length.pack()
entry_length = tk.Entry(window)
entry_length.pack()
button_generate = tk.Button(window, text="Generate Password", command=generate_password)
button_generate.pack(pady=10)
label_result = tk.Label(window, text="", font=("Arial", 12), wraplength=350)
label_result.pack(pady=10)
window.mainloop()