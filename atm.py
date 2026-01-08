import sys

class Account:
    def __init__(self, acc_num, pin, balance):
        self.acc_num = acc_num
        self.pin = pin
        self.balance = balance

    def withdraw(self, amount):
        # TODO: Check if amount > balance. If not, subtract and return True.
        if amount > balance:
            return False
        else:
            balance -= amount
        pass

# --- SETUP DATA ---
# This acts as our "Bank Database"
accounts = {
    "101": Account("101", "1234", 500),
    "102": Account("102", "8888", 1000)
}

# --- MAIN PROGRAM ---
print("Welcome to Machhapuchchhre Bank Limited!")
acc_input = input("Enter Account Number: ")

if acc_input in accounts:
    user = accounts[acc_input]
    pin_input = input("Enter PIN: ")
    
    if pin_input == user.pin:
        print("\nLogin Successful!")
        while True:
            print("\n1. Balance  2. Deposit  3. Withdraw  4. Exit")
            choice = input("Choose an option: ")
            
            if choice == "1":
                print(f"Balance: ${user.balance}")
            # TODO: Add choice 2 and 3 logic here
            elif choice == "2":
                deposit_amt = float(input("Enter deposit amount: "))
                user.balance += deposit_amt
                print(f"Deposited: NRs.{deposit_amt}. New Balance: NRs.{user.balance}")
            elif choice == "3":
                withdraw_amt = float(input("Enter withdrawal amount:"))
                if user.withdraw(withdraw_amt):
                    print(f"Withdrew: NRs.{withdraw_amt}. New Balance: NRs.{user.balance}")
                else:
                    print("Insufficient funds.")
            elif choice == "4":
                print("Goodbye!")
                break
    else:
        print("Incorrect PIN.")
else:
    print("Account not found.")