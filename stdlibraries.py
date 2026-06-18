# print(dir())
# for i in dir():
#     print(i)
#
# print('X'*20)
#
# for i in dir(__builtins__):
#     print(i)
#
# help(print)

# # HEART MAKING PROGRAM

from turtle import *
color("black","red")
begin_fill()
left(140)
forward(111.65)
for i in range(200):
    right(1)
    forward(1)
left(120)
for i in range(200):
    right(1)
    forward(1)
forward(111.65)
end_fill()
done()

import random
import datetime
import timeit

# x = random.randint(1,20)
# print(x)
# date = datetime.datetime.now()
# print(date)
#
# dob = datetime.date(2009, 7, 18)
# today = datetime.date.today()
# age = today.year - dob.year
# print(age)

# print('-'.join(str(num) for num in range(100)))
# print(timeit.timeit("'-'.join(str(num) for num in range(100))",number=100))
#
# x = datetime.datetime.now()

from Functions import factorial
print(factorial(5))
