# for i in range(1,11):
#     for j in range(1,11):
#         print(f'{i} x {j} = {i * j}')
#     print('x'*20)
#     print(f'This is table of {i+1}')

# a = [1,2,3,4,5,6]
# s = 1
# for i in range(20):
#     s+=i
# print(s)

color = ["red","green","blue"]
fruit = ["apple", "banana", "cherry"]
for x in color:
    for y in fruit:
        print(x,y)

# color = ["red","yellow","invisible"]
# fruit = ["apple", "banana", "cherry"]
# for x,y in zip(color,fruit) :
#     print(x,y)

# dic1 = {'key1':'value23','key2':'value12','key3':'values'}
# for k,v in dic1.items() :
#     print(k,v)

car = {'key1':[2025,2026],
       'key4':('violet','red'),
       'key2':'Honda',
       'key3':{'original':'original','copy':'Duplicate'}
       }
a = list(car.keys())
b = sorted(a,reverse=True)
print(b)
for i in b:
    value = car[i]
    print(value)