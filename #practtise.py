#practtise.py

class circle:
    def __init__(self,radius):
        self.radius = radius

    def area (self):
        return (22/7) * self.radius ** 2

    def perimeter(self):
        return 2 * (22/7) * self.radius

c1 = circle(21)
print(c1.area())
print(c1.perimeter())


class Employee: 
    def __init__(self,role,dept,salary):
        self.role = role
        self.dept = dept
        self.salary = salary

    def showdetails(self):
        print("role =",self.role)
        print("dept =",self.dept)
        print("salary =",self.salary)

e1 = Employee("accountant","finance","60000")
e1.showdetails()


class ENGINEER(Employee):
    def __init__(self,name,age):
        self.name = name
        self.age = age
        super().__init__("Engineer","IT","75,000")

enggg1 = ENGINEER("elon musk",40)    
enggg1.showdetails()


class order:
    def __init__(self,item,price):
        self.item = item
        self.price = price
    def __gt__(self,odr2):
        return self.price > odr2.price

odr1 = order("chips",20)
odr2 = order("tea",15)

print(odr1 > odr2)