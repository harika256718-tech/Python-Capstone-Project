
import sqlite3
import logging

logging.basicConfig(
    filename="expense.log",
    level=logging.ERROR
)

def create_database():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_expense(title, amount, category):
    if not title.strip() or not category.strip():
        print("Title and category are required.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO expenses (title, amount, category) VALUES (?, ?, ?)",
        (title, amount, category)
    )

    conn.commit()
    conn.close()
    print("Expense added successfully!")


def view_expenses():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")
    records = cursor.fetchall()

    for record in records:
        print(record)

    conn.close()


def update_expense(expense_id, title, amount, category):
    if not title.strip() or not category.strip() or amount <= 0:
        print("Enter valid expense details.")
        return

    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE expenses SET title=?, amount=?, category=? WHERE id=?",
        (title, amount, category, expense_id)
    )

    conn.commit()
    print("Expense updated!" if cursor.rowcount else "Expense not found.")
    conn.close()


def delete_expense(expense_id):
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id=?",
        (expense_id,)
    )

    conn.commit()
    print("Expense deleted!" if cursor.rowcount else "Expense not found.")
    conn.close()


def main():
    create_database()

    while True:
        print("\n--- EXPENSE TRACKER ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. Exit")

        try:
            choice = input("Enter choice: ")

            if choice == "1":
                title = input("Enter title: ")
                amount = float(input("Enter amount: "))
                category = input("Enter category: ")
                add_expense(title, amount, category)

            elif choice == "2":
                view_expenses()

            elif choice == "3":
                expense_id = int(input("Enter expense ID: "))
                title = input("Enter new title: ")
                amount = float(input("Enter new amount: "))
                category = input("Enter new category: ")
                update_expense(expense_id, title, amount, category)

            elif choice == "4":
                expense_id = int(input("Enter expense ID: "))
                delete_expense(expense_id)

            elif choice == "5":
                print("Thank you!")
                break

            else:
                print("Invalid choice.")

        except (ValueError, sqlite3.Error) as error:
            logging.exception("Application error")
            print("Invalid input or database error:", error)


if __name__ == "__main__":
    main()
