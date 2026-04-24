balance = 1000
transactions = []

def check_balance():
    print("Current Balance:", balance)

def deposit(amount):
    global balance
    balance += amount
    transactions.append(f"Deposited {amount}")
    print("Amount Deposited")

def withdraw(amount):
    global balance
    if amount <= balance:
        balance -= amount
        transactions.append(f"Withdrawn {amount}")
        print("Amount Withdrawn")
    else:
        print("Insufficient Balance")

def show_statement():
    print("\nTransaction History:")
    if transactions:
        for t in transactions:
            print(t)
    else:
        print("No transactions yet")