# Bank Account Simulation using Python (demo account, fictional data)
from datetime import datetime

FILE = "bank_data.txt"
balance = 5000
pin = "1234"
history = []

def save_data():
    f = open(FILE, "w")
    f.write(str(balance) + "\n" + pin + "\n" + "\n".join(history) + "\n")
    f.close()

def load_data():
    global balance, pin, history
    try:
        lines = open(FILE).read().split("\n")
        balance, pin = int(lines[0]), lines[1]
        history = [x for x in lines[2:] if x != ""]
    except FileNotFoundError:
        save_data()

def get_amount(text):
    try:
        amount = int(input(text))
    except ValueError:
        print("Please type numbers only.")
        return 0
    if amount <= 0:
        print("Amount must be more than 0.")
        return 0
    return amount

def add_record(kind, amount):
    time = datetime.now().strftime("%d-%m-%Y %H:%M")
    history.append(time + "," + kind + "," + str(amount) + "," + str(balance))
    save_data()

load_data()
logged_in = False
for i in range(3):
    acc = input("Enter account number: ")
    p = input("Enter PIN: ")
    if acc == "1001" and p == pin:
        print("Login successful. Welcome!")
        logged_in = True
        break
    print("Wrong account number or PIN.", 2 - i, "attempt(s) left.")
if not logged_in:
    print("Account locked for this session.")

while logged_in:
    print()
    print("1. Balance  2. Deposit  3. Withdraw  4. Mini statement  5. Change PIN  6. Logout")
    choice = input("Choose an option: ")
    if choice == "1":
        print("Balance: Rs.", balance)
    elif choice == "2":
        amount = get_amount("Enter amount to deposit: ")
        if amount > 0:
            balance = balance + amount
            add_record("Deposit", amount)
            print("Deposited. New balance: Rs.", balance)
    elif choice == "3":
        amount = get_amount("Enter amount to withdraw: ")
        if amount > balance:
            print("Insufficient balance.")
        elif amount > 0:
            balance = balance - amount
            add_record("Withdraw", amount)
            print("Withdrawn. New balance: Rs.", balance)
    elif choice == "4":
        print("Mini statement (last 5):")
        if len(history) == 0:
            print("No transactions yet.")
        for r in history[-5:]:
            t = r.split(",")
            print(t[0], " ", t[1].ljust(8), t[2].rjust(5), "  Balance:", t[3])
    elif choice == "5":
        if input("Enter old PIN: ") != pin:
            print("Wrong old PIN.")
        else:
            new = input("Enter new 4-digit PIN: ")
            if len(new) == 4 and new.isdigit():
                pin = new
                save_data()
                print("PIN changed successfully.")
            else:
                print("PIN must be exactly 4 digits.")
    elif choice == "6":
        print("Logged out. Data saved. Thank you!")
        break
    else:
        print("Invalid choice. Please select 1 to 6.")
