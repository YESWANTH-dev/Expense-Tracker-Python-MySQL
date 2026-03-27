from services.user_service import register_user, login_user
from services.expense_service import add_expense, monthly_summary
from datetime import datetime

print("==== EXPENSE TRACKER ====")

while True:
    print("\n1. Register\n2. Login\n3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        u = input("Username: ")
        p = input("Password: ")
        register_user(u, p)

    elif choice == "2":
        u = input("Username: ")
        p = input("Password: ")
        user_id = login_user(u, p)

        if user_id:
            print("✅ Login successful")
            while True:
                print("\n1. Add Expense\n2. View Summary\n3. Logout")
                ch = input("Choose: ")

                if ch == "1":
                    cat = input("Category: ")
                    amt = float(input("Amount: "))
                    
                    date_input = input("Date (DD-MM-YY): ")
                    
                    try:
                        formatted_date = datetime.strptime(date_input, "%d-%m-%y").strftime("%Y-%m-%d")
                        add_expense(user_id, cat, amt, formatted_date)
                    except ValueError:
                        print("❌ Invalid date format. Please use DD-MM-YY")

                elif ch == "2":
                    monthly_summary(user_id)

                elif ch == "3":
                    break
        else:
            print("❌ Invalid login")

    elif choice == "3":
        break