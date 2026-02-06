import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sunny@123#",
        database="expense_tracker"
    )

if __name__ == "__main__":
    conn = get_connection()
    if conn.is_connected():
        print("Database connected Successfully")
    conn.close()