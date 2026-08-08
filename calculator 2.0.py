import tkinter as tk

window = tk.Tk()

window.title("Calculator 2.0")
window.geometry("400x350")
window.resizable(False, False) # User window ko bada ya chhota nahi kar payega. Professional apps mein ye common hai.

heading = tk.Label( 
    window, 
    text = "Calculator 2.0", 
    font=("Arial", 18, "bold")
)

heading.grid(row=0, column= 0, columnspan= 2)

first_number = tk.Entry(window)
tk.Label(window, text= "First Number").grid(row=1, column= 0, padx= 10, pady=5) # padx= 10 ➡️ Left aur Right se 10 pixels ki spacing.
first_number.grid(row= 1, column= 1, padx= 10, pady=5)                         

second_number = tk.Entry(window)
tk.Label(window, text= "Second Number").grid(row=2, column=0, padx=10, pady=5)  # pady= 5 ⬆️ Upar aur Neeche se 5 pixels ki spacing.
second_number.grid(row= 2, column=1, padx= 10, pady=5)

def add():
    try:
        num1 = int(first_number.get())
        num2 = int(second_number.get())
        result = num1 + num2
        result_label.config(text= f"Result: {result}")
    except:
        result_label.config(text= "Invalid Input")

add_button = tk.Button(window, text= "Add", width=12, command= add)
add_button.grid(row=3, column=0, padx=10, pady=10)

def sub():
    try:
        num1 = int(first_number.get())
        num2 = int(second_number.get())
        result = num1 - num2
        result_label.config(text= f"Result: {result}")
    except:
        result_label.config(text= "Invalid Input")

sub_button = tk.Button(window, text= "Subtract", width=12, command= sub)
sub_button.grid(row=3, column=1, padx=10, pady=10)

def mul():
    try:
        num1 = int(first_number.get())
        num2 = int(second_number.get())
        result = num1 * num2
        result_label.config(text= f"Result: {result}")
    except:
        result_label.config(text= "Invalid Input")

mul_button = tk.Button(window, text= "Multiply", width=12, command= mul)
mul_button.grid(row=4, column=0, padx=10, pady=10)

def div():
    try:
        num1 = int(first_number.get())
        num2 = int(second_number.get())
        result = num1 / num2
        result_label.config(text= f"Result: {result}")
    except:
        result_label.config(text= "Invalid Input")

div_button = tk.Button(window, text= "Divide", width=12, command= div)
div_button.grid(row=4, column=1, padx=10, pady=10)

result_label = tk.Label(window, text= "Result")
result_label.grid(row=5, column= 0, columnspan= 2, pady= 10)

def clear():
    first_number.delete(0, tk.END)  # Isme '0' ka mtlb pehle character se aur 'tk.END' ka mtlb last tak delete
    second_number.delete(0, tk.END)
    result_label.config(text="Result")

clear_button = tk.Button(
    window, 
    text="Clear", 
    width= 12, 
    command= clear
)
clear_button.grid(row= 6, column= 0, padx= 10, pady= 10)

def exit_app():
    window.destroy()

exit_button = tk.Button(
    window,
    text= "Exit",
    width= 12,
    command= exit_app
)
exit_button.grid(row= 6, column=1, padx= 10, pady=10)



window.mainloop()