# 04website.py
site = 'www.google.org'

def connect_login(): #구현=기술=정의 
    id = input('본인인증 email입력 ')
    pwd = int(input('본인인증 pwd입력 '))
    if id=='sky@gg.com' and pwd==1234 :
        return True
    else:
        return False
        
ok_success = connect_login() #함수호출=함수call
print(ok_success)
