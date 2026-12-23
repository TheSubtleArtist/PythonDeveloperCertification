"""
Encapsulation with BankAccount

Create a class BankAccount that encapsulates a private balance. 
Provide methods to deposit, withdraw, and print the balance. 
Prevent direct access to the balance from outside the class.

Requirements

    The class should have a private attribute for balance (e.g., self.__balance).
    Provide deposit(amount), withdraw(amount), and print_balance() methods.
    Prevent direct access to the balance from outside the class.
    Demonstrate usage by creating an account, depositing, withdrawing, and printing the balance.
"""

class BankAccount:

    # we are not sending a balance to the class because it needs to be a private attribute
    def __init__(self):
        # create the private attribute
        self.__balance=0

    def deposit(self, amount):
        if amount <=0:
            print("Deposit amount must be greater than $0.")
        else:
            self.__balance += amount
            self.print_balance()

    def withdraw(self, amount):
        #if amount <=0:
        #    print("Withdrwal amount must be greater than $0")
        #    return
        if amount > self.__balance:
            print("Insufficient funds")
        else:
            self.__balance -= amount
            self.print_balance()

    def print_balance(self):
        print(f"Balance: {self.__balance}")

if __name__ == '__main__':

    # create the object but send to values for any attributes
    account = BankAccount()
    account.deposit(100)
    account.withdraw(50)
    account.withdraw(100)

