# python file 4
light = input("light color :")

if(light == "red"):
    print("stop")
elif(light == "green"):
    print("go")
elif(light == "yellow"):
    print("look")
else:
    print("light is broken")


marks = input("marks : ")
if(marks >= 90):
    print("A")
elif(marks >= 80 and marks < 90):
    print("B")
elif(marks >= 60 and marks < 80):
    print("C")
else:
    print("FAIL")
