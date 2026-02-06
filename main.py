import tkinter as tk
from tkinter import ttk, messagebox
from expense_dao import get_categories, add_expense, fetch_expenses

#----------------MAIN WINDOW----------------
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("650x500")
root.resizable(False, False)

#----------------VARIABLES----------------
amount_var = tk.StringVar()
date_var = tk.StringVar()
desc_var = tk.StringVar()
category_var = tk.StringVar()

#----------------FUNCTIONS----------------
def load_categories():
    categories = get_categories()
    category_dropdown["values"] = [c[1] for c in categories]
    if categories:
        category_dropdown.current(0)

def load_expenses():
    for row in expense_table.get_children():
        expense_table.delete(row)
    expenses = fetch_expenses()
    for exp in expenses:
        expense_table.insert("", tk.END, values=exp)

def submit_expense():
    amount = amount_var.get()
    date = date_var.get()
    description  =desc_var.get()
    category_name = category_var.get()
    if not amount or not date:
        messagebox.showerror("Error", "Amount and date are required")
        return
    categories = get_categories()
    category_id = None
    for c in categories:
        if c[1] == category_name:
            category_id = c[0]
            break
    
    try:
        add_expense(category_id, float(amount), date, description)
        messagebox.showinfo("Success", "Expense added successfully")
        amount_var.set("")
        date_var.set("")
        desc_var.set("")
        load_categories()
    except Exception as e:
        messagebox.showerror("Error", str(e))

#----------------UI LAYOUT----------------
tk.Label(root, text="Add Expense", font=("Arial", 16, "bold")).pack(pady=10)

form_frame = tk.Frame(root)
form_frame.pack()

#AMOUNT
tk.Label(form_frame, text="Amount").grid(row=0, column=0, padx=5, pady=5)
tk.Entry(form_frame, textvariable=amount_var).grid(row=0, column=1)

#DATE
tk.Label(form_frame, text="DATE (YYYY-MM-DD)").grid(row=1, column=0, padx=5, pady=5)
tk.Entry(form_frame, textvariable=date_var).grid(row=1, column=1)

#CATEGORY
tk.Label(form_frame, text="Category").grid(row=2, column=0, padx=5, pady=5)
category_dropdown = ttk.Combobox(form_frame, textvariable=category_var, state="readonly")
category_dropdown.grid(row=2, column=1)

#DESCRIPTION
tk.Label(form_frame, text="Description").grid(row=3, column=0, padx=5, pady=5)
tk.Entry(form_frame, textvariable=desc_var).grid(row=3, column=1)

#BUTTON
tk.Button(root, text="Add Expense", command=submit_expense).pack(pady=10)

#----------------EXPENSE TABLE----------------
columns = ("ID", "Category", "Amount", "Date", "Description")
expense_table = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    expense_table.heading(col, text=col)
    expense_table.column(col, width=120)
expense_table.pack(pady=10)

load_categories()
load_expenses()
root.mainloop()