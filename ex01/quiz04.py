import random

# ✅ List 방법 - 중복 확인을 if문으로 직접 처리
lotto_list = []
while len(lotto_list) < 6:
    num = random.randint(1, 45)
    if num not in lotto_list:   # 중복 확인
        lotto_list.append(num)

lotto_list.sort()
print("List 방법:", lotto_list)


# ✅ Set 방법 - Set은 자동으로 중복 제거
lotto_set = set()
while len(lotto_set) < 6:
    num = random.randint(1, 45)
    lotto_set.add(num)          # 중복이면 자동 무시됨

print("Set 방법:", sorted(lotto_set))