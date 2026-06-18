ip = '192.168.0.117'
print(ip)
cln_num = ''
for i in range(0,len(ip)):
    if ip[i] in '0123456789':
        cln_num = cln_num + ip[i]
print(int(cln_num))
#
for i in range(0,100):
    if (i == 12):
        break
    print(i)
#
# for v in 'aohfiuyoic':
#     if v == 'i':
#         continue
#     print(v)
#
# groc = ['egg','pasta','milk','cheese','bread','roti']
# for i in groc:
#     if i == 'bread':
#         print('I Dont Buy ' + i)
#         continue
#     print('I buy '+ i)
#
n = int(input("Enter any Number: "))
if n>1:
    for i in range(2,n):
        if n % i == 0:
            print(f'\n{n} is not a prime number')
            print('Reason')
            print(f'{i} * {n//i} is {n}')
            break

    else:
            print(f'{n} is a prime number')
else:
    print(f'{n} is not a prime number')
#
# print(f'Number of characters in article are: {num}')
# for i in range(5):
#     if i ==3:
#         break
#     print(i)