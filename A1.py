import tkinter as tk
import random
choices = ["Rock", "Paper", "Scissors"]
def play(user):
    computer = random.choice(choices)
    user_label.config(text="You: " + user)
    comp_label.config(text="Computer: " + computer)
    if user == computer:
        result_label.config(text="Tie!")
    elif (user, computer) in [("Rock","Scissors"),
                               ("Paper","Rock"),
                               ("Scissors","Paper")]:
        result_label.config(text="You Win!")
    else:
        result_label.config(text="Computer Wins!")
def reset():
    user_label.config(text="You: ")
    comp_label.config(text="Computer: ")
    result_label.config(text="")
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("350x300")
for choice in choices:
    tk.Button(root, text=choice, width=10,
              command=lambda c=choice: play(c)).pack(pady=5)
user_label = tk.Label(root, text="You: ")
user_label.pack()
comp_label = tk.Label(root, text="Computer: ")
comp_label.pack()
result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=10)
tk.Button(root, text="Reset", command=reset).pack()
root.mainloop()