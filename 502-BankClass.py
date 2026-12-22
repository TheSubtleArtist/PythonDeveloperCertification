"""
Assignment Description:
The purpose of this assignment is to provide practical exposure to Python's Object-Oriented Programming (OOP) principles. 
You'll create a simple bank account management system with classes, objects, attributes, and methods.


Task:

Create a BankAccount class and a Bank class.
The BankAccount class should have the following attributes: 
- account_number
- account_holder
- balance. 
It should also have the following methods: 
- deposit()
- withdraw().
The Bank class should manage multiple bank accounts. 
It should have methods to add_account(), remove_account() and get_total_assets().


Requirements:

1. Use OOP principles to design and implement the BankAccount and Bank classes.
2. BankAccount should not allow withdrawal if the balance is insufficient.
3. The Bank should store multiple BankAccount instances and manage them.
4. The Bank's get_total_assets() method should return the sum of the balances of all its accounts.


Deliverables:
bank_system.py - The source code of the Python script which implements and demonstrates the BankAccount and Bank classes.
"""


class Bank:
    def __init__(self, bank_name):
        self.accounts = {}
        self.bank_name = bank_name

    def config(self):
        print("Bank Configured")

    def add_account(self):
        print("Adding Account")

    def remove_account(self):
        print("Account Removed")

    def get_total_assets(self):
        print("Total Assets are a Secret")

class BankAccount:

    def __init__(self, account_number, account_holder, balance=0):

        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self):
        print("Deposit Complete")

    def withdrawal(self):
        print("You have less money now")

# Show a menu
def show_menu(menu):
    print('\n', '*'*3, 'Main Menu', '*'*3)
    for key, value in menu.items():
        print(f'{key}: {value.title()}')

def get_menu_option(menu):
    while True:
        choice = input("Please select an option: ").strip()
        if choice in menu:
            return choice
        print("Invalid Option. Please input a value from the menu.")

main_menu = {
    "1" : myBank.add_account(),
    "2" : myBank.remove_account(),
    "3" : "Make Deposit",
    "4" : "Make Withdrawal",
    "5" : "View Total Assets"
}

methods_and_functions = {
    "1":"Add Account",
    "2":"Delete Account",
    "3":"Make Deposit", 
    "4":"Make Withdrawal",
    "5":"View Total Assets",
    "0":"Exit"
}

if __name__  == '__main__':
    import sys
    main_option = ""
    # Make sure user enters a vlue available in the Main Menu
    print("Welcome to Fictitious Bank")
    myBank = Bank("Fictitious")
    if not myBank.accounts:
        print("You currently have no accounts. Please add one.")
        myBank.add_account
    while main_option != "0":
        show_menu(main_menu)
        main_option = get_menu_option(main_menu)
        print(f"You've selected: {main_menu[main_option]}")
        if main_option == "0":
            sys.exit("Good-Bye")
        else:
            print(methods_and_functions[main_option])


        


    