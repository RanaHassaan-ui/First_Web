# #BANKING SYSTEM EXERCISE
#
import datetime

class BankAccount():

    @staticmethod
    def _current_time(self):
         time = datetime.datetime.now()
         return time

    def __init__(self,name,balance):
        self._name = name
        self.__balance = balance
        print(f'\nAccount is created for {name}\n')
        self.transactions = [(BankAccount._current_time(self),balance)]
        self.show_transaction()

    def deposit(self,amount):
        if amount > 0:
            self.__balance += amount
            self.show()
            self.transactions.append((BankAccount._current_time(self),amount))

    def withdraw(self,amount):
        if amount > 0 and self.__balance >= amount:
            self.__balance -= amount
            self.show()
            self.transactions.append((BankAccount._current_time(self),-amount))
        else:
            print('Yeda Samjha Hai Kya')

    def show(self):
        print(f"Now {self._name}'s balance is {self.__balance}")

    def show_transaction(self):
        for date,amount in self.transactions:
            if amount > 0:
                transaction = 'deposit'
            else:
                transaction = 'withdraw'
                amount *= -1
            print(f'{amount} is {transaction} on {date}')


name = input('Enter your name: ')
balance = float(input('Enter your balance: '))

client1 = BankAccount(name,balance)
withdraw = int(input('Enter amount to withdraw: '))
client1.__balance = 200
client1._BankAccount__balance = 120     # Mingled Name
print(client1.__dict__)
client1.deposit(0)
client1.withdraw(withdraw)
#client1.show()
client1.show_transaction()


name = input('Enter your name: ')
balance = float(input('Enter your balance: '))

client2 = BankAccount(name,balance)
withdraw = int(input('Enter amount to withdraw: '))

#client.deposit(10)
client2.withdraw(withdraw)
#client2.show()

class Songs:
    """
    Class to represent songs
    Attributes:
        Title(str): title of the song:
        Artist(Name)

    """