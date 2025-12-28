# Smart Expense Tracker

A Python-based application to track personal expenses, visualize spending, set budgets, and predict future expenses. Built using **Tkinter (GUI)**, **MySQL (database)**, and **Matplotlib (data visualization)**.  

This project demonstrates real-world application development skills, including database integration, GUI design, data visualization, and predictive analytics.

---

## Features

- Add, view, and manage expenses with categories and descriptions  
- Category-wise and monthly summaries of spending  
- Budget alerts for exceeding limits  
- Predict next month’s spending based on past data  
- Export reports to CSV or Excel  
- Visualize data with charts and graphs  
- User-friendly GUI interface  
- Input validation and error handling  
- Modular and maintainable code structure  

---

## Installation


1. Install Python dependencies:

```bash
pip install -r requirements.txt
```

3. Set up MySQL database:

- Create a database named `expense_tracker`.  
- Create a `.env` file in the project root:

```
DB_HOST=127.0.0.1
DB_USER=UserName
DB_PASSWORD=yourpassword
DB_NAME=expense_tracker
```

## Usage

1. Run the application:

```
python main.py
```

2. Use the GUI to:  
   - Add new expenses  
   - View all expenses  
   - See category-wise summaries  
   - Check monthly spending  
   - Get budget alerts  
   - Predict next month’s spending  
   - Export data to CSV or Excel

---

## Project Structure

```
Smart-Expense-Tracker/
│ main.py                 # Main GUI application
│ utils.py                # Helper functions (budget, prediction, etc.)
│ models.py               # Database functions
│ db_config.py            # Database connection setup
│ requirements.txt        # Python dependencies
│ .env                    # Database credentials (not pushed to GitHub)
│ README.md               # Project documentation
```

