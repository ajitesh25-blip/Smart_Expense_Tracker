import tkinter as tk
from tkinter import messagebox
from models import add_expense, category_summary
from utils import (
    validate_date, validate_amount, plot_category_summary,
    budget_alert, predict_next_month, export_to_csv, export_to_excel
)

def submit_expense():
    date = date_entry.get()
    amount = amount_entry.get()
    category = category_entry.get()
    description = desc_entry.get()

    if not validate_date(date):
        messagebox.showerror("Error", "Invalid date format!")
        return
    if not validate_amount(amount):
        messagebox.showerror("Error", "Invalid amount!")
        return

    add_expense(date, float(amount), category, description)
    messagebox.showinfo("Success", "Expense added successfully!")

def show_category_chart():
    results = category_summary()
    plot_category_summary(results)

def show_budget_alert():
    month = month_entry.get()
    try:
        budget = float(budget_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Invalid budget amount!")
        return
    alert_msg = budget_alert(month, budget)
    messagebox.showinfo("Budget Alert", alert_msg)

def show_prediction():
    pred = predict_next_month()
    messagebox.showinfo("Prediction", pred)

def export_csv():
    msg = export_to_csv()
    messagebox.showinfo("Export CSV", msg)

def export_excel():
    msg = export_to_excel()
    messagebox.showinfo("Export Excel", msg)


root = tk.Tk()
root.title("Smart Expense Tracker")


tk.Label(root, text="Date (YYYY-MM-DD)").grid(row=0, column=0)
tk.Label(root, text="Amount").grid(row=1, column=0)
tk.Label(root, text="Category").grid(row=2, column=0)
tk.Label(root, text="Description").grid(row=3, column=0)

date_entry = tk.Entry(root)
amount_entry = tk.Entry(root)
category_entry = tk.Entry(root)
desc_entry = tk.Entry(root)

date_entry.grid(row=0, column=1)
amount_entry.grid(row=1, column=1)
category_entry.grid(row=2, column=1)
desc_entry.grid(row=3, column=1)

tk.Button(root, text="Add Expense", command=submit_expense).grid(row=4, column=0, columnspan=2)


tk.Button(root, text="Category Chart", command=show_category_chart).grid(row=5, column=0, columnspan=2)


tk.Label(root, text="Month (YYYY-MM)").grid(row=6, column=0)
month_entry = tk.Entry(root)
month_entry.grid(row=6, column=1)

tk.Label(root, text="Budget Limit").grid(row=7, column=0)
budget_entry = tk.Entry(root)
budget_entry.grid(row=7, column=1)

tk.Button(root, text="Check Budget", command=show_budget_alert).grid(row=8, column=0, columnspan=2)


tk.Button(root, text="Predict Next Month", command=show_prediction).grid(row=9, column=0, columnspan=2)


tk.Button(root, text="Export CSV", command=export_csv).grid(row=10, column=0)
tk.Button(root, text="Export Excel", command=export_excel).grid(row=10, column=1)

root.mainloop()