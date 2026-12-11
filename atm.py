import json
import os

FILE_NAME = "accounts.json"


# Load accounts
def load_accounts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return {}


# Save accounts
def save_accounts(accounts):
    with open(FILE_NAME, "w") as file:
        json.dump(accounts, file, indent=4)


# Create account
def create_account(accounts):
    print("\n===== CREATE ACCOUNT =====")
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        print("Account already exists!")
        return

    name = input("Enter Name: ")
    pin = input("Create 4-digit PIN: ")
    balance = float(input("Enter Initial Deposit: ₹"))

    accounts[acc_no] = {
        "name": name,
        "pin": pin,
        "balance": balance
    }

    save_accounts(accounts)
    print("Account Created Successfully!")


# Login
def login(accounts):
    print("\n===== LOGIN =====")
    acc_no = input("Account Number: ")
    pin = input("PIN: ")

    if acc_no in accounts and accounts[acc_no]["pin"] == pin:
        print(f"\nWelcome {accounts[acc_no]['name']}!")
        atm_menu(accounts, acc_no)
    else:
        print("Invalid Account Number or PIN!")


# ATM Menu
def atm_menu(accounts, acc_no):
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Change PIN")
        print("5. Logout")

        choice = input("Enter Choice: ")

        if choice == "1":
            print(f"Available Balance: ₹{accounts[acc_no]['balance']:.2f}")

        elif choice == "2":
            amount = int(input("Enter Deposit Amount: ₹"))
            accounts[acc_no]["balance"] += amount
            save_accounts(accounts)
            print("Deposit Successful!")

        elif choice == "3":
            amount = int(input("Enter Withdrawal Amount: ₹"))

            if amount <= accounts[acc_no]["balance"]:
                accounts[acc_no]["balance"] -= amount
                save_accounts(accounts)
                print("Withdrawal Successful!")
            else:
                print("Insufficient Balance!")

        elif choice == "4":
            old_pin = input("Enter Old PIN: ")

            if old_pin == accounts[acc_no]["pin"]:
                new_pin = input("Enter New PIN: ")
                accounts[acc_no]["pin"] = new_pin
                save_accounts(accounts)
                print("PIN Changed Successfully!")
            else:
                print("Incorrect PIN!")

        elif choice == "5":
            print("Logged Out Successfully.")
            break

        else:
            print("Invalid Choice!")


# Main Program
def main():
    accounts = load_accounts()

    while True:
        print("\n========== ATM MANAGEMENT SYSTEM ==========")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            create_account(accounts)

        elif choice == "2":
            login(accounts)

        elif choice == "3":
            print("Thank You for Using ATM Management System!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()