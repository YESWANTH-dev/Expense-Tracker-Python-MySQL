import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="MyNewPassword123!",
        database="expense_tracker"
    )
