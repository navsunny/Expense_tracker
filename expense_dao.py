from db import get_connection
#--------------CATEGORY FUNCTIONS--------------
def get_categories():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT category_id, category_name FROM categories")
    categories = cursor.fetchall()
    conn.close()
    return categories

#--------------EXPENSE FUNCTIONS--------------
def add_expense(category_id, amount, expense_date, description):
    conn = get_connection()
    cursor = conn.cursor()
    query= """
    INSERT INTO expenses (category_id, amount, expense_date, description)
    VALUES (%s, %s, %s, %s)
    """
    cursor.execute(query, (category_id, amount, expense_date, description))
    conn.commit()
    conn.close()

#--------------FETCHING EXPENSES--------------
def fetch_expenses():
    conn = get_connection()
    cursor = conn.cursor()
    query = """
    SELECT e.expense_id, c.category_name, e.amount, e.expense_date, e.description
    FROM expenses e
    JOIN categories c ON e.category_id = c.category_id
    ORDER BY e.expense_date DESC
    """
    cursor.execute(query)
    expenses = cursor.fetchall()
    conn.close()
    return expenses

#--------------DELETE EXPENSES--------------
def delete_expense(expense_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE expense_id = %s", (expense_id,))
    conn.commit
    conn.close