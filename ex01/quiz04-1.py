import random

best_record = None 

while True: #조건 없이 무한 반복
    print("1.게임시작 2.최고기록 확인 3.종료")
    choice = int(input(">>> : "))
    
    if choice ==1:
        com = random.randint(1,99)
        print(f"com : {com}")
        count = 0

        while True:
            user = int(input("수 입력 : "))
            count += 1

            if user < com:
                print("up")
            elif user > com:
                print("down")
            else:
                print("정답")
                if best_record is None or count < best_record:
                    print("최고기록 갱신")
                    best_record = count
                break
    elif choice ==2:
        if best_record is None:
            print("게임 먼저 진행하세요")
        else:
            print(f"최고 기록 : {best_record}")

    elif choice ==3:
        print("종료합니다")
        break            
