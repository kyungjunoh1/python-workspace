url = "http://naver.com"
my_str = url.replace("http://","") #규칙 1
print(my_str)
my_str = my_str[:my_str.index(".")]# 규칙 2 my_str[0:5] 5직전까지
print(my_str)
password = my_str[:3] + str(len(my_str)) + str(my_str.count("e")) + "!"
print("{0}의 비밀번호는 {1} 입니다.".format(url, password))