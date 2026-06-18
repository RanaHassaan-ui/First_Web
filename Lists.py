# var_list = [1,2,3,4,5,6,'Rana']
# vars_list = [1,2,3,4,5,6,['gang'],'Rana']
# list_3 = list((1,2,3,4,5,6,'Rana'))
# #print(list_3[0::])
# a = ['a','r','c','g','r','y']
# c = [1,6,3,2,-4,3,4,]
# b = [4,5,6,['rest'],'g']
# a.extend('4')
# print(a)
# print(a+b)
# b.pop(3)
# print(b)
# print(a.count('r'))
# c.sort(reverse=True)
# print(c)
# a.sort(reverse=False)
# print(a)
# a[2] = 9
# print(a)

# #lIST COMPREHENSION
#
# n =[1,2,3,4,5,6,7,8,9,]
# square = []
# for i in n:
#     square.append(i**2)
# print(square)
#
# print('x '*20)
#
# square = [i**2 for i in n]
# print(square)
#
# a = input('Enter Your Name : ')
# name = []
# for l in a:
# 	name.append(l)
# print(name)
#
# print('x '*20)
#
# name = [l for l in a]
# print(name)
#
# # WITH CONDITION

# even =[i for i in range(20) if i % 2 == 0]
# print(even)

# # NESTED FOR AND IF
#
# my_list = []
# a = [1,2,3]
# b = [4,5,6]
# for i in a:
#     for j in b:
#         my_list.append(i*j)
# print(my_list)
#
# my_list = [i*j for i in a for j in b if i*j != 10 if i*j != 15]
# print(my_list)

# list_ = [['A','B','C'],['D','E','F'],['G','H','I']]
# list_s = []
# for l in list_:
#     if'G' not in l:
#         list_s.append(l)
#     else:
#         list_s.append('List was skipped')
# print(list_s)
#
# print('X '*30)
#
# list_sc = [l if'G' not in l else 'List was skipped' for l in list_ ]
# print(list_sc)
