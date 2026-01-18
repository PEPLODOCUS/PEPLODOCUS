# initialising the main window
import tkinter as tk
from multiprocessing.resource_tracker import ensure_running

root = tk.Tk()
root.title("Calculator")
root.geometry("300x300")

def click_button(item):
    entry.insert(tk.END, item)


# initialising the display
entry = tk.Entry(root, width=40, font=("Arial", 20))
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=20)

buttons = [
    '7','8','9','/',
    '4','5','6','*',
    '1','2','3','-',
    'c','0','=','+'
]

row_val = 1
col_val = 0

for button in buttons:

    #if button == 'c':
     #   action = clear_field
    #elif button == '=':
     #   action = calculate
    #else:
     #   action = lambda x=button: click_button(x)

    button = tk.Button(root, text=button, command=lambda x=button: click_button(x)
)
    button.grid(row=row_val, column=col_val, padx=0.25, pady=10)
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1


root.mainloop()