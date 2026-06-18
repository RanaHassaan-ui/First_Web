# class map():
#     material = 'house'
#     print(f'I built a {material}')

# House1 = map()
# House2 = map()
# House3 = map()
#
# House1.material = '\nI built New House With New Cement'
# print(House1.material)
# House1.mat2 = 'Which is Very Good'
# print(House1.mat2)

# House2.material = 'I built New House With Old Cement\n'
# print(House2.material)
#
# House3.material = 'I built New House With Fresh Cement\n'
# print(House3.material)

# class Maps:
#     material = 'house'
#     print(f'I built a {material}')
#     def addition(self):
#         x = 2 + 54
#         return x
#
# House = Maps()
# print(House.addition())
#
# house2 = Maps()
# house2.material = 'New House Material'
# print(house2.material)

# #INITIALIZATION FUNCTION

class Maps:

    def __init__(self,material):
        self.material = 'house'
        print(f'I built with {material}')
    def addition(self):
        x = 2 + 54
        return x

House = Maps('New Material ')
House1 = Maps('old Material')
House2= Maps('fresh material')
print(House.addition())

# #CLASS EXERCISE

# class kettle():
#     #  #UNIVERSAL ATTRIBUTE
#     power = 'Electricity'
#     def __init__(self,maker,price):
#         self.maker = maker
#         self.price = price
#         self.on = False
#
#     def switch(self):
#         self.on = True
#
# kenwood = kettle('Kenwood',100)
# Haier = kettle('Haier',200)
# print(kenwood.maker)
# print(kenwood.on)
# kenwood.switch()
# print(kenwood.on)
# print(Haier.maker)
# print(kenwood.power)
# print(Haier.power)
#
# #  #CLASS NAME SPACES
# print('X '*30)
# print(kettle.__dict__)
# print(kenwood.__dict__)
# print(Haier.__dict__)
#
# print('X '*30)
# kenwood.model = 2019
# print(kettle.power)
#
# print(kettle.__dict__)
# print(kenwood.__dict__)
#
# print('X '*30)
#
# kettle.power = 'Battery'
# print(kettle.power)
# print(kenwood.power)
# print(Haier.power)
#
# print(kettle.__dict__)
# print(kenwood.__dict__)
# print(Haier.__dict__)
# print('X '*30)
# kenwood.power = 'solar AC'
# Haier.power = 'solar DC'
# print(kenwood.power)
# print(Haier.power)
# print(kettle.__dict__)
# print(kenwood.__dict__)
# print(Haier.__dict__)