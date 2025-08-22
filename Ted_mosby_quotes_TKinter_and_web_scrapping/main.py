from tkinter import *
from data import Getquote
import random
ted_quotes = Getquote
new_data = ted_quotes.ted_said

def ted_mosby_new_quote():
    ted_text = random.choice(new_data)
    canvas.itemconfig(quote_text,text=ted_text)

window = Tk()
window.title("TED Says...")
window.config(padx=50, pady=50)

canvas = Canvas(width=300, height=414)
background_img = PhotoImage(file="background.png")
canvas.create_image(150, 207, image=background_img)
quote_text = canvas.create_text(150, 207, text="Ted Quote Goes HERE", width=250, font=("Arial", 10, "bold"), fill="black")
canvas.grid(row=0, column=0)

kanye_img = PhotoImage(file="ted.png",)
kanye_button = Button(image=kanye_img, highlightthickness=0,command=ted_mosby_new_quote)
kanye_button.grid(row=1, column=0)

ted_mosby_new_quote()

window.mainloop()