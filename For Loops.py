# l_1 = (1,4,9,16,25,36,49,64,81,100)
# ch = 'Best Programmer in The World'
# x = 81
# ind = 0
# for ch_1 in l_1:
#     if ch_1 == x:
#         print("Number Found at Index",ind)
#     ind+=1
# else :
#     print('Goodbye')

# RANGE

# s = range(10)
# for x in range(5,15):
#     print(x)

# TABLE OF GIVEN NO.

A = int(input('Please Enter Your Number : '))
for x in range(A,A*10+A,A):
    print("Congratulations!!!",x)

# PASS STATEMENT
for z in range(1,11):
    pass


# i = 10
# a = 0
# for x in range(i+1):
#     a += x
# print(a)

# n = int(input('Please Enter a Number : '))
# f = 1
# for x in range(1,n+1):
#     f *= x
# print("Factorial is",f)

# a = ['shirt','Garments','Pant','shoe','Slippers']
#
# num = len(a)
# for x in range(num):
#     print(a[x])
# print('X'*30)
# for i in a:
#     print(i+" Very cool")

#TUPLE UNPACKING

# T = [(1,2),(3,4),(5,6),(7,8)]
# x = tuple(range(18))
# for i in x:
#     print(i)
# for i in T:
# print(i)
# fruit = ('apple','banana','pear','orange')
# for x in enumerate(fruit):
#     print(x)
#
# f = ['a','b','c']
# for x in f:
#     print(x)
#
# for i in range(2):
#     for j in range(2):
#         print(i+j)