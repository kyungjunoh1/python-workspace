name = None
while True:
    print("=="*20)
    print("1.이름 입력")
    print("2.성적 3과목 입력")
    print("3.이름출력")
    print("4.합")
    print("5.평균")
    print("6.종료")
    print("=="*20)
    num = int( input(">>> : ") )
    if num == 1:
        name = input("이름 입력 : ")
    elif num == 2:
        kor = int(input("국어 입력 : "))
        eng = int(input("영어 입력 : "))
        math = int(input("수학 입력 : "))
    elif num == 3:
        print("이름 출력 : ",name)
    elif num == 4:
        avg = (kor+eng+math) / 3
        print("합 : ", (kor+eng+math))
    elif num == 5:
        print("평균 : ",avg)
    elif num == 6:
        break;