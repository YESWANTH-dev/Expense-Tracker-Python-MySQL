from db.db_config import get_connection

def add_expense(user_id, category, amount, date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO expenses (user_id, category, amount, expense_date) VALUES (%s, %s, %s, %s)",
        (user_id, category, amount, date)
    )
    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Expense added")

def monthly_summary(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        WHERE user_id = %s
        GROUP BY category
    """, (user_id,))
    
    results = cursor.fetchall()
    cursor.close()
    conn.close()

    print("\n📊 Monthly Expense Summary")
    for category, total in results:
        print(f"{category}: ₹{total}")
