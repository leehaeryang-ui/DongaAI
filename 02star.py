# 02star.py

# 해결1 ] for 문에 for 중첩
# 해결2 ] while 반복

"""
★
★★
★★★
★★★★
★★★★★

"""
# a = 0
# while a<5:
#     a=a+1
#     print('★'*a)

# a = 0
# while 0<a<5:
#     a=(a-1)
#     print('★'*(a-1))

# print()
# print()

# for k in range(1,6):
#     for j in range(0,k,1):
#         print('♧', end=' ')
#     print()

# for star in range (1,6):
#     for j in range(star):
#         print('★', end='  ')
#     print()


a = 0
while True:
    a = a+1
    print('★' * a)
    if a == 5:
        break


print()
print()

i = 0
while True:
    i = i + 1
    for j in range(i):
        print('★', end='  ')
    print()
    if i == 5:
        break

