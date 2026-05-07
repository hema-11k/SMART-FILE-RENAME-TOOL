import os
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk

def select_folder():
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        folder_path.set(folder_selected)
        update_file_count()

def update_file_count():
    folder = folder_path.get()
    if folder:
        files = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]
        file_count_label.config(text=f"Total Files: {len(files)}")

def rename_files():
    folder = folder_path.get()
    prefix = prefix_entry.get()

    if not folder:
        status_label.config(text="⚠ Please select a folder!", foreground="red")
        return

    if not prefix:
        status_label.config(text="⚠ Please enter a prefix!", foreground="red")
        return

    files = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]
    count = 1

    for file in files:
        old_path = os.path.join(folder, file)
        name, extension = os.path.splitext(file)
        new_name = f"{prefix}_{count}{extension}"
        new_path = os.path.join(folder, new_name)
        os.rename(old_path, new_path)
        count += 1

    status_label.config(text="✅ Files renamed successfully!", foreground="green")
    update_file_count()

# Main Window
root = tk.Tk()
root.title("Smart File Rename Tool")
root.geometry("500x300")
root.resizable(False, False)

folder_path = tk.StringVar()

# Title
title_label = tk.Label(root, text="Smart File Rename Tool", font=("Times New Roman", 16, "bold"))
title_label.pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

# Folder Selection
tk.Label(frame, text="Select Folder:").grid(row=0, column=0, sticky="w", padx=5, pady=5)
tk.Entry(frame, textvariable=folder_path, width=35).grid(row=0, column=1, padx=5)
ttk.Button(frame, text="Browse", command=select_folder).grid(row=0, column=2, padx=5)

# Prefix Entry
tk.Label(frame, text="Enter Prefix:").grid(row=1, column=0, sticky="w", padx=5, pady=5)
prefix_entry = tk.Entry(frame, width=37)
prefix_entry.grid(row=1, column=1, padx=5)

# Rename Button
rename_btn = tk.Button(root, text="Rename Files", command=rename_files, bg="#FF88E1", fg="white", width=20)
rename_btn.pack(pady=15)

# File Count
file_count_label = tk.Label(root, text="Total Files: 0", font=("Times New Roman", 10))
file_count_label.pack()

# Status
status_label = tk.Label(root, text="", font=("Times New Roman", 10))
status_label.pack(pady=5)

root.mainloop()