# def addition(x):
#     y = x + 10
#     return y
#
# x = int(input("Enter a number: "))
# print(addition(x))
#
# z = addition(x)
# def subtraction(x):
#     y = z - 10
#     return y
#
# print(subtraction(x))
#
# def greet(name):
#     return name
#
# name = input("What is your name :")
# greet(name)
#
# def name(*args):
#     print(args[0])
#     print(args[1])
#     print(args[3])
#
# name('Ali','safa','Ahmed','Yoyo')
#
# def sum_fun(*args):
#     result = 0
#     for i in args:
#         result += i
#     return result
# print(sum_fun(1,2,3,4,5,6,7,8,9,))
# def greeting(name,*args,named_value):
#     print("Hello "+name+"!")
#     for i in args:
#         print("Hello, " + i + "!")
#     print(named_value)
# greeting("Mohsin",'Rana','Nadeem','kjwfiowhj','oewfihoiwhf',named_value = 'wiouyiw')
#
#
# def myfun(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")
#
# myfun(fname = 'Rana',mname = 'Hassaan',lname = 'Nadeem')

# SCOPE OF A GLOBAL VARIABLE

# clothes = 'dirty clothes'
# def wash(cleanclothes):
#     global clothes
#     clothes = cleanclothes
#     print(clothes)
#
# print(clothes)
#
# wash('Clean Clothes')
# print(clothes)

# Non Loacal Key Word
#
# def fun1():
#     def fun2():
#         print("Hello World")
#     fun2()
#     print(5)
#
# fun1()
#
# def wash():
#     # Enclosing function
#     clothes = 'Clean but Weyt'
#     def drying():
#         # Nested Function
#         nonlocal clothes
#         clothes = 'Dry and Clean'
#         print(clothes)
#     drying()
#     print(clothes)
#
# wash()

#  # FACTORIAL OF A NUMBER

def factorial(n):

            f = 1
            for i in range(1,n+1):
                f*=i

            return f

n = int(input("Enter a number : "))
print(f'factorial of {n} is {factorial(n)}')
#
# import os
#
# list_os = os.walk('C:\\Users\\Hassaan Nadeem\\PycharmProjects\\PythonProject')
#
# a = input('Enter Any File Name : ')
# for root,directories,files in list_os:
#     # print(root)
#     for i in files:
#         if a in i:
#             print(i)
        #print(i)
    # for j in directories:
    #     print(j)

# # MINI PROJECT EXERCISE
#
# import os
#
# def list_dir(s):
#
#     def dir_list(d):
#
#         nonlocal tab_stop
#         files = os.listdir(d)
#         for f in files:
#             curr_dir = os.path.join(d, f)
#             if os.path.isdir(curr_dir):
#                 print('\t'*tab_stop + 'Directory: ' + f)
#                 tab_stop += 1
#                 dir_list(curr_dir)
#                 tab_stop -= 1
#             else:
#                 print(f)
#     tab_stop = 0
#     if os.path.exists(s):
#         print(s)
#         dir_list(s)
#     else:
#         print(f'{s} does not exist')
#
#
# list_dir('C:\\Users\\Hassaan Nadeem\\PycharmProjects\\PythonProject')













