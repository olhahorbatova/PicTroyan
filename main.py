import tkinter as tk
from tkinter import filedialog, messagebox
from logic import injection, extractor

selected_file = ""
last_len = 0
last_header = 0


def choose_file():
    global selected_file
    path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg *.jpeg")])
    if path:
        selected_file = path
        file_label.config(text=path)


def encrypt():
    global last_len, last_header
    text = text_box.get("1.0", tk.END).strip()

    if not selected_file or not text:
        messagebox.showwarning("Error", "Choose image for encrypt")
        return

    _, list1, total = injection(selected_file, text)
    last_len = len(list1)
    last_header = total - 32
    messagebox.showinfo("Succses", "Text was hidden cat_secret.png")


def decrypt():
    if not selected_file:
        messagebox.showwarning("Error", "Choose image for decrypt!")
        return

    result = extractor(selected_file, last_len, last_header)
    text_box.delete("1.0", tk.END)
    text_box.insert("1.0", result)


root = tk.Tk()
root.title("PicTroyan")
root.geometry("450x350")

tk.Button(root, text="Choose Image", command=choose_file).pack(pady=10)
file_label = tk.Label(root, text="No file selected", wraplength=400)
file_label.pack()

text_box = tk.Text(root, height=8, width=50)
text_box.pack(pady=10)

tk.Button(root, text="Encrypt", command=encrypt).pack(pady=5)
tk.Button(root, text="Decrypt", command=decrypt).pack(pady=5)

root.mainloop()