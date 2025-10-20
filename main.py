import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import database
import analysis

database.init_db()

def add_entry():
    date = date_entry.get()
    usage = usage_entry.get()
    category = category_box.get()

    if not date or not usage or not category:
        messagebox.showwarning("Input Error", "Please fill all fields!")
        return

    try:
        usage = float(usage)
    except ValueError:
        messagebox.showerror("Invalid Input", "Usage must be a number.")
        return

    database.insert_usage(date, usage, category)
    messagebox.showinfo("Success", "Entry added successfully!")
    clear_fields()
    load_data()

def load_data():
    for i in table.get_children():
        table.delete(i)

    for row in database.fetch_all():
        table.insert("", "end", values=row)

def analyze_personal():
    analysis.analyze_personal_data()

def load_real_dataset():
    path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
    if path:
        analysis.analyze_real_dataset(path)

def clear_fields():
    date_entry.delete(0, tk.END)
    usage_entry.delete(0, tk.END)
    category_box.set("")

# --- GUI Setup ---
root = tk.Tk()
root.title("💧 Water Consumption Analyzer")
root.geometry("900x600")
root.configure(bg="#e3f2fd")

# --- Input Frame ---
input_frame = tk.Frame(root, bg="#bbdefb", pady=10)
input_frame.pack(fill="x")

tk.Label(input_frame, text="Date (YYYY-MM-DD):", font=("Arial",12), bg="#bbdefb").grid(row=0, column=0, padx=5)
date_entry = tk.Entry(input_frame, width=20)
date_entry.grid(row=0, column=1, padx=5)

tk.Label(input_frame, text="Usage (Liters):", font=("Arial",12), bg="#bbdefb").grid(row=0, column=2, padx=5)
usage_entry = tk.Entry(input_frame, width=20)
usage_entry.grid(row=0, column=3, padx=5)

tk.Label(input_frame, text="Category:", font=("Arial",12), bg="#bbdefb").grid(row=0, column=4, padx=5)
category_box = ttk.Combobox(input_frame, values=["Drinking","Cooking","Cleaning","Gardening","Other"])
category_box.grid(row=0, column=5, padx=5)

tk.Button(input_frame, text="Add Entry", command=add_entry, bg="#64b5f6", font=("Arial",12)).grid(row=0, column=6, padx=10)

# --- Table Frame ---
table_frame = tk.Frame(root, bg="#e3f2fd", pady=10)
table_frame.pack(fill="both", expand=True)

cols = ("ID", "Date", "Usage (Liters)", "Category")
table = ttk.Treeview(table_frame, columns=cols, show="headings", height=15)
for col in cols:
    table.heading(col, text=col)
    table.column(col, width=150)
table.pack(fill="both", expand=True, padx=10, pady=10)

# --- Buttons ---
btn_frame = tk.Frame(root, bg="#e3f2fd")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Analyze Personal Data", command=analyze_personal, bg="#4caf50", fg="white", font=("Arial",12,"bold")).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="Load Real Dataset", command=load_real_dataset, bg="#ff9800", fg="white", font=("Arial",12,"bold")).grid(row=0, column=1, padx=10)

load_data()
root.mainloop()
