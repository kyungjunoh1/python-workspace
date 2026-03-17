money,j=0,0;
money = int(input('요금을 투입 하세요 : '))
while True:
    print("==========커피 자판기==========")
    print("1. 커피(200)\t2. 코코아(250)\t3. 반환\t4. 종료\n")
    j = int(input("메뉴를 선택하세요>>> "))
    if j == 4:  break
    elif ((j == 1 and money < 200) or (j == 2 and money< 250)):
        print("요금이 부족합니다")
    elif j == 1: print("맛있게 드세요");money -= 200
    elif j == 2: print("맛있게 드세요");money -= 250
    elif j == 3:print('반환 금액 : ',money);money=0
    else:        print("잘못입력하셨습니다")
print('프로그램 종료')