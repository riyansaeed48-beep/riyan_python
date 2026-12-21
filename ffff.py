#f = open("demo.txt","r")
#data = f.read()
#print(data)
#print(type(data))
#f.close()


#f = open("demo.txt","r")
#data = f.read(5)
#print(data)
#f.close()


#f = open("demo.txt","r")
#line1 = f.readline()
#print(line1)

#line2 = f.readline()
#print(line2)
#f.close()


#f = open("demo.txt","w")
#f.write("I want to become billioner")
#f.close()

#f = open("demo.txt","a")
#f.write("\nI want to know new things.")
#f.close()

#f = open('sample.txt',"w")
#f.close()

#f = open("demo.txt","r+")
#f.write("abc.")
#print(f.read())
#f.close()

#f = open("demo.txt","w+")
#print(f.read())
#f.write("abc")
#f.close()

#f = open("demo.txt","a+")
#print(f.read())
#f.write("abc")
#f.close()

#with open("demo.txt","r") as f:
    #data = f.read()
    #print(data)

#with open("demo.txt","w") as f:
    #f.write("new data")

#f = open('sample.txt',"w")
#f.close()

#import os
#os.remove ("sample.txt")

def replace_word():
    with open("python.txt","w") as f:
        f.write("Hi everyone\nWe are learning filei/o")
        f.write("\nusing Java.\nI like programming in Java.")
    with open("python.txt","r") as f:
        data = f.read()
    new_data = data.replace("Java","python")
    print(new_data)

def check_for_word():    
    word = "learning"
    with open("python.txt","r")as f:
        data = f.read()
        if(word in data):
            print("found")
        else:
            print("not found")

check_for_word()

def check_for_line():
    word = "python"
    data = True
    line_no = 1
    with open("python.txt","r")as f:
        while data:
            data =  f.readline()
            if(word in data):
                print(line_no)
                return
            line_no += 1
    return-1

check_for_line()

count = 0
with open("python.txt","r")as f:
    data = f.read()
    nums = data.split(",")
    for val in nums:
        if(int(val) %2 == 0):
            count += 1
print(count) 