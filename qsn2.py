from datetime import datetime

CUSTOMERS_FILE = "customers.txt"
TRANSACTIONS_FILE = "transactions.txt"


def load_customers():
    customers = {}
    try:
        with open(CUSTOMERS_FILE, "r") as f:
            for line in f:
                name, acc, bal = line.strip().split(",")
                customers[acc] = [name, float(bal)]
    except FileNotFoundError:
        print("No customers file found yet.")
    return customers


def save_customers(customers):
    with open(CUSTOMERS_FILE, "w") as f:
        for acc, data in customers.items():
            f.write(f"{data[0]},{acc},{data[1]}\n")


def log_transaction(acc, action, amount, balance):
    with open(TRANSACTIONS_FILE, "a") as f:
        f.write(f"{datetime.now()}, {acc}, {action}, {amount}, Balance: {balance}\n")


def deposit(customers):
    acc = input("Enter account number: ")
    if acc not in customers:
        print("Account not found.")
        return
    try:
        amount = float(input("Enter deposit amount: "))
        customers[acc][1] += amount
        save_customers(customers)
        log_transaction(acc, "Deposit", amount, customers[acc][1])
        print("Deposit successful. New Balance:", customers[acc][1])
    except ValueError:
        print("Invalid amount.")


def withdraw(customers):
    acc = input("Enter account number: ")
    if acc not in customers:
        print("Account not found.")
        return
    try:
        amount = float(input("Enter withdrawal amount: "))
        if amount > customers[acc][1]:
            print("Insufficient balance.")
            return
        customers[acc][1] -= amount
        save_customers(customers)
        log_transaction(acc, "Withdraw", amount, customers[acc][1])
        print("Withdrawal successful. New Balance:", customers[acc][1])
    except ValueError:
        print("Invalid amount.")


def view(customers):
    if not customers:
        print("No customers found.")
    else:
        for acc, data in customers.items():
            print(f"{data[0]} | Acc: {acc} | Balance: {data[1]}")


def main():
    customers = load_customers()
    while True:
        print("\n1. View Customers")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice = input("Choose: ")
        if choice == "1":
            view(customers)
        elif choice == "2":
            deposit(customers)
        elif choice == "3":
            withdraw(customers)
        elif choice == "4":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
