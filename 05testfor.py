# 05testfor.py

# 해결 1 ] 중첩없이 for 반복문 하나 혹은 while 반복문
# 1~300까지 출력


# for i in range (1, 301):
#     print(i)


# num = 1
# while num <=300:
#     print(num)
#     num += 1

#     for k in range(1,301,1):
#         print(k, end='\t')
#         if k%10 == 0:
#             print()


for k in range(1,301,1):
        print(k, end='\t')
        if k%5 == 0:
            print()