# movies = []
# movie1 = input('Enter 1st movie name:')
# movie2 = input('Enter 2nd movie name:')
# movie3 = input('Enter 3rd movie name:')
# movies.append(movie1)
# movies.append(movie2)
# movies.append(movie3)
# print(movies)
# kil1 = [1,2,3,4,3,2,1]
# kil2 = [1,2,3,4]
# copy_1 = kil1.copy()
# copy_1.reverse()
# if copy_1 == kil1:
#     print("List is Palindrome")
# else:
#     print("List is not Palindrome")
# a = ['A','R','O','I','H','T','F','B','J']
# a.sort()
# print(a)
#
# def fact(n):
#     f = 1
#     for i in range(1,n+1):
#         f *= i
#         i+=1
#
#
#     return f
#
# n = int(input('Enter a number: '))
# print(f'The factorial of {n} is {fact(n)}')
#
# def recfun(n):
#     if n == 1:
#         return 1
#     else:
#         return n*recfun(n-1)
#
# n = int(input('Enter a number: '))
# print(recfun(n))

import datetime

class Khali_Bank:

    @staticmethod
    def current_time():
        return datetime.datetime.now()

    def __init__(self,name,balance):
        self.name = name
        self.balance = balance
        print(f'Account is created for {name}')
        self.transaction = [(Khali_Bank.current_time(),balance)]


    def deposit(self,amount):
        self.balance += amount
        cleint1.show()
        self.transaction.append((Khali_Bank.current_time(),self.balance))

    def withdraw(self,amount):
        self.balance -= amount
        cleint1.show()
        self.transaction.append((Khali_Bank.current_time(), self.balance))

    def show(self):
        print(f'Now Account balance is {self.balance}')

    def show_transaction(self):
        for date,time in self.transaction:
            if amount > 0:
                transaction = 'Deposit'
            else:
                transaction = 'Withdraw'
            print(f'{amount} is {transaction} on {datetime.datetime.now()}')


name = input('Enter your name: ')
balance = int(input('Enter your balance: '))
cleint1 = Khali_Bank(name,balance)
cleint1.deposit(100)
cleint1.withdraw(120)
cleint1.show_transaction()














