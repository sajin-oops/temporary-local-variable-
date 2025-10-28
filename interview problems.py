class Person:
    def __init__(self,name):
        self.name = name

    def getAge(self):
        print(self.name)

P1 = Person("SKY")

P1.getAge()
'''
O/P
SKY
'''
class Person:
    def __init__(self,name):
        __name__ = name

    def getAge(self):
        print(__name__)

P1 = Person("SKY")
P1.getAge()

'''
O/P
__main__
'''
