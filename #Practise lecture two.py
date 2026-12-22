#Practise lecture two.py

#str = "i am riyan"
#print(str.count("a"))

#str1 = "apna collage"
#print(len(str1))

#str = "i $am $riyan studing $python"
##print(str.count("$"))

#conditional statement
#light = "red"
#"if(light == "red"):
    #print("stop")
#elif(light == "yellow"):
    #print("look")
#elif(light =="green"):
    #print("go")
#else:
    #print("light is broken")



marks = int(input("enter student marks:"))
if(marks >=90):
    print("grade = A")
elif(marks >= 80, marks and  90):
    print("grade = B")
elif(marks >= 70, marks and 80):
    print("grade = C")
else:
    print("grade = F")


#nesting

age = 15
if("age >= 18"):
    if("age >=70"):
        print("cannot drive")
    print("can drive")


num = int(input("enter no:"))

if(num % 2 == 0):
    print("even")
else:
    print("odd")

a = int(input("enter first no:"))
b = int(input("enter second no:"))
c = int(input("enter third no:"))
if(a>b and a>c):
    print(a)
elif(b>c):
    print(b)
else:
    print(c)

x = int(input("enter no:"))
if(x % 5 == 0):
    print("multiple of 5")
else:
    print("not a multiple")
