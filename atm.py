# Simple ATM Simulator

balance = 5000
correct_pin = "1234"


# Function: Check Balance
def check_balance():
    print(f"Your current balance is: ₹{balance}")


# Function: Deposit
def deposit():
    global balance
    amount = float(input("Enter amount to deposit: ₹"))

    if amount > 0:
        balance += amount
        print(f"₹{amount} deposited successfully.")
        print(f"New balance: ₹{balance}")
    else:
        print("Invalid amount.")


# Function: Withdraw
def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: ₹"))

    if amount <= 0:
        print("Invalid amount.")
    elif amount > balance:
        print("Insufficient balance.")
    else:
        balance -= amount
        print(f"₹{amount} withdrawn successfully.")
        print(f"Remaining balance: ₹{balance}")


# PIN Login
print("===== Welcome to Simple ATM =====")

pin = input("Enter your 4-digit PIN: ")

if pin == correct_pin:

    print("\nLogin successful!")

    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            print("Thank you for using the ATM!")
            break

        else:
            print("Invalid choice. Please try again.")

else:
    print("Incorrect PIN. Access denied.")