import sys

def gen_list(n):
    s = 0
    while s < n:
        yield s
        s += 1

my_gen = gen_list(1000)
print(sys.getsizeof(my_gen))

itr_list = []

for val in my_gen:
    itr_list.append(val)

print(sys.getsizeof(itr_list))
print(itr_list)





