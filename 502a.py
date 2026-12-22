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

class BankAccount:

    def __init__(self, account_number, account_holder, balance=0):

        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, deposit_amount):
        if deposit_amount <= 0:
            print("You must deposit at least $1")
            return
        self.balance += deposit_amount
        print("Deposit Complete")
        return self.balance

    def withdraw(self, withdrawal_amount):
        if self.balance < withdrawal_amount or withdrawal_amount <= 0:
            print("You cannot perform a transaction resulting in a negative balance")
            return
        self.balance -= withdrawal_amount
        print("You have less money now")
        return self.balance

    
class Bank:
    def __init__(self, bank_name):
        # Create the account storage dictionary
        self.bank_accounts = {}
        self.bank_name = bank_name

    def config(self):
        print("Bank Configured")

    def add_account(self, new_account):
        print("Adding Account")
        # Does the account already exist?
        if new_account.account_number in self.bank_accounts:
            raise ValueError("Account already exists")
        # Use the account_number in new_account as the key for adding new_account to the accounts
        self.bank_accounts[new_account.account_number] = new_account    
    
    def remove_account(self, account_number):
        if account_number not in self.bank_accounts:
            raise ValueError("Account does not exist")
        print("Account Removed")
        # pop function removes the bank account based on the account_number key
        return self.bank_accounts.pop(account_number, None)
        
    def get_total_assets(self):
        return sum(account.balance for account in self.bank_accounts.values())

if __name__  == '__main__':
    print("Welcome to Fictitious Bank")

    # Create the Bank
    myBank = Bank("Fictitious")

    # Create Three Accounts
    alice = BankAccount("1001", "Alice", 1000)
    bob = BankAccount("1002", "Bob", 50)
    charlie = BankAccount("1003", "Charlie")

    # Add all three accounts to the bank
    myBank.add_account(alice)
    myBank.add_account(bob)
    myBank.add_account(charlie)


    # display total assets
    print(myBank.get_total_assets())

    # make a deposit
    charlie.deposit(500)
    # make a withdrawal
    alice.withdraw(100)
    # Remove an account
    myBank.remove_account("1002")

    # display total assets
    print(myBank.get_total_assets())

