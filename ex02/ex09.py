class TestCalss:
    name = "홍길동"
    def __init__(self):
        self.addr = "주소저장"
    @classmethod
    def test01(cls):
        print("test01 : ", cls.name )

#TestCalss.test01()
TestCalss.test01()
print(TestCalss.name)
#print(TestCalss.addr)
