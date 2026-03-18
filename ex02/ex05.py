'''
file = open("C:\\웹 개발(풀스택+AI)/python workspace/test2.txt","a")
file.write("222222")
file.close()
'''
'''
file = open("C:\\웹 개발(풀스택+AI)/python workspace/test2.txt","r")
str_= file.read;
file.close()
print(str_)
'''
file = open("C:\\웹 개발(풀스택+AI)/python workspace/test.jpg","rb")
image = file.read()
file.close()

file = open("C:\\웹 개발(풀스택+AI)/python workspace/복사이미지.jpg","wb")
file.write(image)
file.close()