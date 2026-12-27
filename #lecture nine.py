#lecture nine.py

class Car:
    def __init__(self,type):
        self.type = type

    @staticmethod
    def start():
        print("car started..")

    @staticmethod   
    def stop():
        print("car stopped..")

class Toyotacar(Car):

    def ___init__(self,name,type):
        super().__init__(type)
        self.name = name
        super().start()

#car1 = Toyotacar("prius","electric")
#print(car1.type)


class person:
    name = "anonymous"

    @classmethod
    def change(cls,name):
        cls.name = name

p1 = person()
#p1.changename("riyan")
print(p1.name)
print(person.name) 


class student:
    def __init__(self,math,phy,chem):
        self.math = math
        self.phy = phy
        self.chem = chem

    @property
    def percentage(self):    
        return str((self.math + self.phy + self.chem) / 3) + "%"

stu1 = student(98,98,35)
print(stu1.percentage)

stu1.phy = 86
print(stu1.percentage)