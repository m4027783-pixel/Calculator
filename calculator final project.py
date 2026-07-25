import tkinter as tk

# Initialize the global string to store mathematical expressions
expression = ""

def press_num(num):
    """Appends a number or operator to the input string and updates the display."""
    global expression
    expression = expression + str(num)
    equation.set(expression)

def equal_press():
    """Evaluates the mathematical expression and displays the result."""
    global expression
    try:
        # eval computes the string expression directly
        total = str(eval(expression))
        equation.set(total)
        # Initialize the expression with the result for further calculation
        expression = total
    except Exception:
        equation.set(" Error ")
        expression = ""

def clear_screen():
    """Clears the input field."""
    global expression
    expression = ""
    equation.set("")

# --- Main Window Setup ---
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("320x450")
root.configure(bg="#202020")  # Dark theme background

# StringVar tracks changes to the entry field text
equation = tk.StringVar()

# --- Display Screen ---
display_field = tk.Entry(
    root, 
    textvariable=equation, 
    font=("Arial", 24), 
    bd=0, 
    insertwidth=4, 
    width=14, 
    bg="#202020", 
    fg="#ffffff", 
    justify="right"
)
# Place display at the top, spanning across all 4 columns
display_field.grid(columnspan=4, ipady=30, padx=10, pady=10)

# --- Button Configuration Layout ---
# Structure: (Button Text, Row, Column, Button Color)
button_layout = [
    ('C', 1, 0, '#d11a2a'), ('(', 1, 1, '#505050'), (')', 1, 2, '#505050'), ('/', 1, 3, '#ff9500'),
    ('7', 2, 0, '#333333'), ('8', 2, 1, '#333333'), ('9', 2, 2, '#333333'), ('*', 2, 3, '#ff9500'),
    ('4', 3, 0, '#333333'), ('5', 3, 1, '#333333'), ('6', 3, 2, '#333333'), ('-', 3, 3, '#ff9500'),
    ('1', 4, 0, '#333333'), ('2', 4, 1, '#333333'), ('3', 4, 2, '#333333'), ('+', 4, 3, '#ff9500'),
    ('0', 5, 0, '#333333'), ('.', 5, 1, '#333333'), ('=', 5, 2, '#ff9500')
]

# --- Dynamic Button Generation ---
for text, row, col, color in button_layout:
    # Assign specific backend functions to action keys
    if text == '=':
        action = equal_press
    elif text == 'C':
        action = clear_screen
    else:
        # Use lambda to safely pass specific characters to the click event
        action = lambda x=text: press_num(x)
        
    # Span the "=" button across two columns for standard layout balance
    col_span = 2 if text == '=' else 1
    
    btn = tk.Button(
        root, 
        text=text, 
        fg='#ffffff', 
        bg=color, 
        font=("Arial", 16, "bold"),
        activebackground="#707070",
        activeforeground="#ffffff",
        bd=0,
        command=action
    )
    
    # Render button to grid layout
    btn.grid(row=row, column=col, columnspan=col_span, sticky="nsew", padx=3, pady=3)

# --- Grid Responsiveness Adjustment ---
# Ensures buttons stretch proportionally when window resizing occurs
for i in range(6):
    root.rowconfigure(i, weight=1)
for j in range(4):
    root.columnconfigure(j, weight=1)

# Start the Tkinter application loop
root.mainloop()
