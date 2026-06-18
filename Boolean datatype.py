print(type(True))
print(type(False))
a,b = 1,4
#  COMPARISON OPERATORS

print(f'{a}=={b} is {a==b}')
print(f'{a}!=1 is {a!=1}')
print(f'{a}>{b} is {a>b}')
print(f'{a}<{b} is {a<b}')
print(f'{a}<={b} is {a<=b}')
print(f'{a}>={b} is {a>=b}')
#
# # KEYWORDS OPERATORS
#
# print(b!=a and b==a)
# print(b!=a or b==a)
# c = b>=a and a==b and (b!=a or b==a)
# print(c)
#
# # IDENTITY OPERATORS ==> is,is not
#
# m = 34                # ==>  NUMBERS
# n = 34
# print(m is n)
# print(n is not m)
# print(id(n))
# print(id(m))
#
# a = 'asdf'
# b = 'asdf'            # ==> STRINGS
# print(id(b))
# print(id(a))
# print(a is not b)
# print(a is b)
#
# p = [1,2,3,4]         #  ==> LISTS
# q = [1,2,3,4]
# print(p is q)
# print(p is not q)
# print(id(p))
# print(id(q))
#
# # IDENTITY OPERATORS ==> not in,in
#
# pin = 'A quick brown fox jumps over the lazy dog'
# word = 'quick'
# print(f'{word in pin}')
#
# a = [1,2,3,6,'f','h','j']
# num = 6
# print(num  in a)
# print(num not in a)