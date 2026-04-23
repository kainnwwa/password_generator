import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import json
import os
from datetime import datetime

def load_history():
    if os.path.exists("passwords.json"):
        with open("passwords.json", "r") as f:
            return json.load(f)
    return []

def save_history(history):
    with open("passwords.json", "w") as f:
        json.dump(history, f, indent=2)

def generate():
    length = length_var.get()
    
    if length < 4:
        messagebox.showerror("Ошибка", "Минимальная длина 4 символа!")
        return
    if length > 32:
        messagebox.showerror("Ошибка", "Максимальная длина 32 символа!")
        return
    
    chars = ""
    if digits_var.get():
        chars += string.digits
    if letters_var.get():
        chars += string.ascii_letters
    if symbols_var.get():
        chars += "!@#$%^&*"
    
    if not chars:
        messagebox.showerror("Ошибка", "Выберите тип символов!")
        return
    
    password = ''.join(random.choice(chars) for _ in range(length))
    password_var.set(password)
    copy_btn.config(state=tk.NORMAL)
    
    history.append({
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "length": length,
        "password": password
    })
    save_history(history)
    update_history()

def copy_password():
    root.clipboard_clear()
    root.clipboard_append(password_var.get())
    messagebox.showinfo("Успех", "Пароль скопирован!")

def update_history():
    for row in tree.get_children():
        tree.delete(row)
    for h in history[-10:]:
        tree.insert("", tk.END, values=(h["date"], h["length"], h["password"]))

def clear_history():
    if messagebox.askyesno("Подтверждение", "Очистить историю?"):
        history.clear()
        save_history(history)
        update_history()

root = tk.Tk()
root.title("Password Generator")
root.geometry("650x550")

history = load_history()

length_var = tk.IntVar(value=12)
digits_var = tk.BooleanVar(value=True)
letters_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=False)
password_var = tk.StringVar()

tk.Label(root, text="Генератор паролей", font=("Arial", 18, "bold")).pack(pady=10)

tk.Label(root, text="Длина пароля (4-32):", font=("Arial", 11)).pack()
scale = tk.Scale(root, from_=4, to=32, orient="horizontal", variable=length_var, length=300)
scale.pack(pady=5)

tk.Checkbutton(root, text="Цифры (0-9)", variable=digits_var).pack()
tk.Checkbutton(root, text="Буквы (A-Z, a-z)", variable=letters_var).pack()
tk.Checkbutton(root, text="Спецсимволы (!@#$%^&*)", variable=symbols_var).pack()

tk.Button(root, text="Сгенерировать пароль", command=generate, bg="green", fg="white", 
          font=("Arial", 11), padx=20, pady=5).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=5)
tk.Entry(frame, textvariable=password_var, width=30, font=("Arial", 11)).pack(side=tk.LEFT, padx=5)
copy_btn = tk.Button(frame, text="Копировать", command=copy_password, bg="orange", state=tk.DISABLED)
copy_btn.pack(side=tk.LEFT)

tk.Label(root, text="История паролей:", font=("Arial", 10, "bold")).pack(pady=5)
tree = ttk.Treeview(root, columns=("Дата", "Длина", "Пароль"), show="headings", height=10)
tree.heading("Дата", text="Дата")
tree.heading("Длина", text="Длина")
tree.heading("Пароль", text="Пароль")
tree.column("Дата", width=130)
tree.column("Длина", width=50)
tree.column("Пароль", width=250)
tree.pack(padx=10, pady=5)

tk.Button(root, text="Очистить историю", command=clear_history, bg="red", fg="white").pack(pady=5)


update_history()

root.mainloop()