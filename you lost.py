from tkinter import *
import random

w = Tk()
w.title("Rock Paper Scissors")
w.geometry("400x400")

c = ["Rock", "Paper", "Scissors"]

def p(u):
    cp = random.choice(c)

    if u == cp:
        r = "It's a Tie!"
    elif (u == "Rock" and cp == "Scissors") or \
         (u == "Paper" and cp == "Rock") or \
         (u == "Scissors" and cp == "Paper"):
        r = "You Win!"
    else:
        r = "Computer Wins!"

    l2.config(text="Your Choice: " + u)
    l3.config(text="Computer Choice: " + cp)
    l4.config(text="Result: " + r)

l1 = Label(w, text="Rock Paper Scissors", font=("Arial", 18, "bold"))
l1.pack(pady=10)

b1 = Button(w, text="Rock", width=15, command=lambda: p("Rock"))
b1.pack(pady=5)

b2 = Button(w, text="Paper", width=15, command=lambda: p("Paper"))
b2.pack(pady=5)

b3 = Button(w, text="Scissors", width=15, command=lambda: p("Scissors"))
b3.pack(pady=5)

l2 = Label(w, text="Your Choice:", font=("Arial", 12))
l2.pack(pady=10)

l3 = Label(w, text="Computer Choice:", font=("Arial", 12))
l3.pack()

l4 = Label(w, text="Result:", font=("Arial", 14, "bold"))
l4.pack(pady=15)

w.mainloop()