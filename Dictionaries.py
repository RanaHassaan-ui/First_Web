# print(dic1)
# print(dic1['key1'])
# print(dic1.get('key6'))
# print(dic1.get('key3'))

car = {'model':[2025,2026],
       'colour':('violet','red'),
       'company':'Honda',
       'docs':{'original':'original','copy':'Duplicate'}
       }
# print(car['colour'][1])
# print(car['company'])
# print(car['docs']['original'])
# print(car['model'][0])
car['model'] = 'Suzuki'
car['tyre'] = 'No Tyres'
# print(car['tyre'])
# print(car.items())
a,b,c,d,e = car.items()
# print(a)
# print(b)
# print(c)
# print(d)
# print(e)

print(car.keys())
k1,k2,k3,k4,k5 = car.keys()
# print(k1)
# print(k2)
# print(k3)
# print(k4)
# print(k5)

v1,v2,v3,v4,v5 = (car.values())
print(v1)
print(v2[1])
print(v3)

new_dic = dict([('model', 'Suzuki'),('company', 'Honda'),('tyre', 'No Tyres')])
print(new_dic)

new_dic.pop('model')
print(new_dic)

new_dic.popitem()
print(new_dic)
del new_dic['company']
print(new_dic)
print(type(new_dic))
