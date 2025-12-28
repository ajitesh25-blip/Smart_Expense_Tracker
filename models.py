from db_config import get_connection

def add_expense(date, amount, category, description):
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO expenses (date, amount, category, description) VALUES (%s, %s, %s, %s)",
                (date, amount, category, description)
            )
            conn.commit()
        except Exception as e:
            print("Error adding expense:", e)
        finally:
            conn.close()

def fetch_all_expenses():
    conn = get_connection()
    if conn is None:
        return []  # return empty list instead of None to prevent crash

    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM expenses")
        rows = cursor.fetchall()
        conn.close()
        return rows
    except Exception as e:
        print("Error fetching expenses:", e)
        return []

def category_summary():
    conn = get_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
        results = cursor.fetchall()
        conn.close()
        return results