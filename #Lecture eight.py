#Lecture eight.py

#name = "Riyan"
    #marks = 79

#s1 = Student()
#print(s1.marks)
#print(s1.name)

#class Car:
    #color = "black"
    #brand = "BMW"

#c1 = Car()
#print(c1.color)
#print(c1.brand)

#class Student:
    #collage_name = "abc collage"
    #def __init__(self,name,marks):
        #self.name = name
        #self.marks = marks
    #def welcome(self):
        #print("welcome student,",self.name)
    #def get_marks(self):
        #return self.marks

#s1 = Student("Riyan",98)
#s1.welcome()
#print(s1.get_marks())

#class student:
    #def __init__(self,name,marks):
        #self.name = name
        #self.marks = marks
    #@staticmethod
    #def hello():
        #print("hello")  
    #def get_avg(self):
        #sum = 0
        #for value in self.marks:
            #sum += value
        #print("hi",self.name,"your avg score is:",sum/3)
#s1 = student("tony bruse",[78,98,59])
#s1.get_avg()
#s1.hello()

#class Account:
    #def __init__(self,bal,acc):
        #self.balance = bal
        #self.account_no = acc
    #def debit(self,amount):
        #self.balance-=amount
        #print("Rs.",amount,"was debited")
        #print("Total balance =", self.get_balance())
    #def credit(self,amount):
        #self.balance+=amount
        #print("Rs.",amount,"was credited")
        #print("Total balance =", self.get_balance())

    #def get_balance(self):
        #return self.balance

#acc1 = Account(10000,12345)
#acc1.debit(1000)
#acc1.credit(500)
#acc1.credit(40000)

#class student:
    #def __init__(self,name):
        #self.name =name
#s1 = student("Riyan")
#print(s1.name)
#del s1.name
#print(s1.name)

class student:
    def __init__(self,name):
        self.__name =name
    def reset_name(self):
        print(self.__name)
    
s1 = student("Riyan")
#print(s1.__name)


class person:
    __name = "anonymous"
    def __hello(self):
        print("helllo person")

    def welcome(self):
        self.__hello()
p1 = (person())
print(p1.welcome())


class Car:
    @staticmethod
    def start():
        print("car started..")

    @staticmethod   
    def stop():
        print("car stopped..")

class Toyotacar(Car):

    def ___init__(self,brand):
        self.brand = brand

class Fortuner(Toyotacar):
    def __init__(self,type):
        self.type = type

car1 = Fortuner("diesel")
car1.start()

class mustang(Fortuner):
    def ___init__(self,color):
        self.color = color

car1 = mustang("black")
car1.start()
    