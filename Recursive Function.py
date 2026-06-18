# def rec_func(n):
#         if n == 1:
#             return 1
#         else:
#             return n*rec_func(n-1)
#
#         f = 1
#
# n = int(input("Enter a number : "))
# rec_func(n)
# print(f'factorial of {n} is {rec_func(n)}')

# # FIBONACCI SERIES
#
# def fib(n):
#     if n <= 2:
#         return n
#     else:
#         return fib(n-1) + fib(n-2)
#
# n = int(input("Enter a number : "))
# fib(n)
# print(fib(n))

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

# # TABLE USING RECURSION

def table(n,i):
    r = n*i
    print(f'{n}x{i} = {r}')
    i += 1
    while i !=11:
        table(n,i)
        break
a = int(input('enter number of table : '))
b = int(input('enter starting number : '))
table(a,b)



