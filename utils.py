from datetime import datetime
import matplotlib.pyplot as plt
from models import fetch_all_expenses
import csv
from openpyxl import Workbook

def validate_date(date_str):
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def validate_amount(amount_str):
    try:
        float(amount_str)
        return True
    except ValueError:
        return False

def plot_category_summary(results):
    if not results:
        print("No data to plot")
        return
    categories = [row[0] for row in results]
    amounts = [float(row[1]) for row in results]
    plt.figure(figsize=(6,6))
    plt.pie(amounts, labels=categories, autopct="%1.1f%%")
    plt.title("Expenses by Category")
    plt.show()

def budget_alert(month, budget_limit):
    expenses = fetch_all_expenses()
    total = sum(
        float(e[2]) for e in expenses 
        if e[1].strftime("%Y-%m").startswith(month)  # convert datetime.date to YYYY-MM string
    )
    if total > budget_limit:
        return f"Alert! You exceeded budget: {budget_limit}. Spent: {total}"
    else:
        return f"Good job! You are within budget. Spent: {total}"

def predict_next_month():
    expenses = fetch_all_expenses()
    if not expenses:
        return "Not enough data to predict spending."

 
    monthly_totals = {}
    for e in expenses:
        # Convert datetime.date to YYYY-MM string
        month_str = e[1].strftime("%Y-%m")
        monthly_totals[month_str] = monthly_totals.get(month_str, 0) + float(e[2])

    
    sorted_months = sorted(monthly_totals.keys())
    last_3_months = sorted_months[-3:]  # last 3 months

    
    last_3_totals = [monthly_totals[m] for m in last_3_months]
    predicted = sum(last_3_totals) / len(last_3_totals)

    return f"Predicted spending next month: {predicted:.2f}"

def export_to_csv(filename="expenses_report.csv"):
    expenses = fetch_all_expenses()
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Date", "Amount", "Category", "Description"])
        writer.writerows(expenses)
    return f"Expenses exported to {filename}"

def export_to_excel(filename="expenses_report.xlsx"):
    expenses = fetch_all_expenses()
    wb = Workbook()
    ws = wb.active
    ws.append(["ID", "Date", "Amount", "Category", "Description"])
    for e in expenses:
        ws.append(e)
    wb.save(filename)
    return f"Expenses exported to {filename}"