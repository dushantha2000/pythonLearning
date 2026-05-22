# create customer class
class Customer :
    # create constructor
    def __init__(self, customer_id, name, email):
        self.customer_id = customer_id
        self.name = name
        self.email = email

class Account:
    def __init__ (self, account_number, balance = 0):
        
        self.account_number = account_number
        self.__balance = balance

    # get the balance because all ready balance is private
    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"Deposit {amount}> New balance {self.__balance}."

        return f"Balance amount must be a positive"

    def withdraw(self, amount):
        if amount > self.__balance :
            return f"Deposit is unsuccessfully because your Withdraw amount is greater than current balance "

        self.__balance -= amount
        return f"Deposit is successfully Your current balance : {self.__balance}"




class Bank :
    def __init__ (self, name):
        self.name =name

        # create the dictionary
        self.customers ={}
        self.accounts ={}

    def add_customer (self, customer_id, name, email):
        # create an object following class Customer
        new_customer = Customer(customer_id, name, email)

        # add to customer data in to the dictionary
        self.customers[customer_id] = new_customer

        return f"Customer {name} added successfully"


    def create_account(self, customer_id, account_number):
        
        if customer_id in  self.customers:
            # don't pass the balance because all ready balance = 0
            new_account = Account (account_number)

            self.accounts[account_number] = new_account

            return f"Account : {account_number} open for customer {self.customers[customer_id].name}"
        else:
            return "customer not found"

    def deposit_ot_account(self, account_number, amount):
        if account_number in self.accounts:
            return self.accounts[account_number].deposit(amount)
        else :
            return "Account nor found"

    def withdraw_ot_account(self, account_number, amount):
         if account_number in self.accounts:
             return self.accounts[account_number].withdraw(amount)
         else :
             return "Account nor found"


    def display_customer(self):
        print("Bank Customers : ")

        for customer_id, customer in self.customers.items() :
            print(f"ID : {customer_id} Name : {customer.name} Email :{customer.email}.")


my_back = Bank("ABC")

print(my_back.add_customer (1,"dushantha majith", "majithdushantha@gmail.com"))
print(my_back.add_customer (2," Kamal", "majithdushantha@gmail.com"))

print(my_back.create_account(1, 1001))
print(my_back.create_account(2, 1002))

print(my_back.deposit_ot_account(1001, 1500))
print(my_back.deposit_ot_account(1002, 1000))

print(my_back.withdraw_ot_account(1001, 500))
print(my_back.withdraw_ot_account(1002, 500))
my_back.display_customer()
