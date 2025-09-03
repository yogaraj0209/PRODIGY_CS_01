import tkinter as tk
from tkinter import ttk, messagebox

# Caesar Cipher Functions
def encrypt(message, shift):
    result = ""
    for char in message:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def decrypt(message, shift):
    return encrypt(message, -shift)

# Handle button click
def process():
    msg = message_entry.get("1.0", tk.END).strip()
    try:
        shift = int(shift_entry.get())
    except ValueError:
        messagebox.showerror("Invalid Input", "Shift must be an integer.")
        return

    action = action_var.get()
    if action == "Encrypt":
        result = encrypt(msg, shift)
    else:
        result = decrypt(msg, shift)

    result_label.config(text=f"Result:\n{result}")

# Set up the main window
root = tk.Tk()
root.title("Caesar Cipher")

# Layout
tk.Label(root, text="Enter Message:").pack(pady=(10, 0))
message_entry = tk.Text(root, height=4, width=50)
message_entry.pack(pady=5)

tk.Label(root, text="Enter Shift Value:").pack()
shift_entry = tk.Entry(root)
shift_entry.pack(pady=5)

action_var = tk.StringVar(value="Encrypt")
ttk.Combobox(root, textvariable=action_var, values=["Encrypt", "Decrypt"]).pack(pady=5)

tk.Button(root, text="Run", command=process).pack(pady=10)

result_label = tk.Label(root, text="Result will appear here", wraplength=400, justify="left")
result_label.pack(pady=10)

# Run the GUI loop
root.mainloop()
