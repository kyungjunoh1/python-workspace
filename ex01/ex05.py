'''
num = 2;
if (num == 1): # 들여쓰기가 일치해야함
    print(111)
    print("일일일")
else:
    print("else 실행")    
print("다음 문장")    
'''
'''
num = 10;
if num > 0:
    print("양의 : " , end=" ")
    if num % 2 == 0:
        print("짝")
    else:
        print("홀")
else:
    print("음수")            
'''
'''
num = 150;
if num > 100:
    print("100보다 크다")
elif num > 50:
    print("50보다 크다")
else:
    print("그 외의 값")        
'''
data = 0;
while True:
    print("1.수 입력")
    print("2.출력")
    num = int(input(">>> : ") )
    if num == 1:
        data = input("입력 : ")
    elif num == 2:
        print("결과 : ",data)    