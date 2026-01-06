import requests

class BankAccount:
    def __init__(self, amount=1000):
        self.balance = amount

    def withdraw(self, amount):
        if self.balance < amount:
            print('Not enough money')
        else:
            self.balance -= amount
            print(f'- ${amount}')

    def show_balance(self):
        print(f'balance: ${self.balance}')

    def send(self, recipient, amount):
        if self.balance < amount:
            print('Not enough money to send')
        else:
            self.balance -= amount
            recipient.balance += amount
            print(f'- ${amount}')
            print(f'you have sent ${amount}')

age = "12"
print(type(age))

def fun():
    pass

print(requests.__name__)
print(fun.__name__)

mono = BankAccount(10000)
pumb = BankAccount(0)

mono.show_balance()
mono.withdraw(1000)
mono.show_balance()

mono.send(pumb, 100)
mono.show_balance()
pumb.show_balance()