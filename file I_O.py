file = open("new file.txt","r")
for i in file:
        print(i)

with open("new file.txt","r") as f:
    for line in f:
            print(line,end='')

with open("new file.txt","r") as f:
    file = f.readlines()
    while file:
        print(file)
        line = f.readlines()

# with open('new file.txt','r') as file:
#     line = file.readlines()
#     print(line)
#     for i in line[::-1]:
#         print(i,end='')
#
# with open('new file.txt','r') as file:
#     ch = file.read()
#     print(ch)
#
# print('*'*50)
#
# for i in ch[::-1]:
#     print(i,end='')

# WRITING FILE

# buc = ['apple','banana','pear','tarbooz']
# with open('Newbuc.txt','w') as tem_buc:
#     for item in buc:
#         print(item,file=tem_buc)

# APPENDING FILE

with open('Newbuc.txt','a+') as tem_buc:
    A = int(input('Please Enter Your Number : '))
    for x in range(A,A*10+A, A):
        print(x,file=tem_buc)








