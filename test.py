class A():
    def __init__(self):
        self.__val = 1
    def __str__(self):
        return str(self.__val)

a = A()
print(a)