# workplay.py  함수의 리턴값 샘플은없죠
USER_ID = 'blue' #전역변수=global variable
USER_PWD = 1234  #전역변수=global variable

def get_google_new(message,count):
    print('get_google_new(message,count) 함수')
    print(message,count)

def gugudan(dan): #dan변수는 매개변수=parameter
    print('workplay.py문서 gugudan(dan)함수')
    for i in range(1,10):
        print(f'{dan} * {i} = {dan*i}')

def lotto():
    print('workplay.py문서 lotto()함수')
    data=[23,41,9,16,7,35]
    print(data)
    

