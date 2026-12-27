#lecture 10.py

print(2 + 2) #4
print(type(2))

print("apna" + "collage") #concatenation
print(type("apna"))

print([1,2,3,4] + [ 1,2,4,5]) #merge


class complex:
    def __init__(self,real,img):
        self.real = real
        self.img = img

    def shownumber(self):
        print(self.real,"i +", self.img,"j")

    def __add__(self,num2):
        newreal = self.real + num2.real
        newimg = self.img + num2.img
        return complex(newreal,newimg)
    
num1 = complex(1,3)
num1.shownumber()

num2 = complex(3,4)
num2.shownumber()

num3 = num1 + num2
num3.shownumber()


class complex:
    def __init__(self,real,img):
        self.real = real
        self.img = img

    def shownumber(self):
        print(self.real,"i +", self.img,"j")

    def __sub__(self,num2):
        newreal = self.real - num2.real
        newimg = self.img - num2.img
        return complex(newreal,newimg)
    
num1 = complex(1,3)
num1.shownumber()

num2 = complex(3,4)
num2.shownumber()

num3 = num1 - num2
num3.shownumber()
