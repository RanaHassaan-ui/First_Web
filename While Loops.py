# a = int(input("enter a number : "))
# b = 1
# while b <= 10 :
#     print(f'{a} * {b} = {a*b}')
#     b+=1
#
# n =(1,4,9,16,25,36,49,64,81,100)
# x  = int(input('Please Enter Your Number : '))
# i = 0
# while i < len(n):
#     if n[i] == x :
#         print("Found at Index ",i)
#     else:
#          print("Finding")
#     i = i + 1
#
# #BREAK STATEMENT
#
# n =(1,4,9,16,25,36,49,64,81,100)
# x  = int(input('Please Enter Your Number : '))
# i = 0
# while i < len(n):
#     if n[i] == x :
#         print("Found at Index ",i)
#         break
#     else:
#         print("Not Found")
#     i = i + 1
#
# # CONTINUE STATEMENT
#
# a  = 1
# while a < 10:
#     if a%2 != 0 :
#         a += 1
#         continue
#     print(a)
#     a+=1
#
# a = int(input('Please Enter Your Number : '))
# s = 0
# i = 1
# while i <= a:
#     s+=i
#     i+=1
# print(s)
#
# a = int(input('Please Enter a Number: '))
# i = 1
# f = 1
# while i <= a:
#     f*=i
#     i+=1
# print("Factorial is = ",f)

# ch = 'programming 4 ease'
# i = 0
# while i < len(ch):
#     if ch[i] == '4':
#         i += 1
#         continue
#     print(ch[i])
#     i = i + 1

# exit = ['up right']
# chosen_exit  =''
# while chosen_exit not in exit:
#     chosen_exit = input('Where Are You : ')
#     if chosen_exit == 'up right':
#         print('Thank  God! You are saved from Death')
#         print('Game over')
#         break
#
# else:
#     print('you get out in first try')