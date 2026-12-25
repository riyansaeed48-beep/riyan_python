#practise lecture five.py
#Qs 1
i = 1
while i <= 100:
    print(i)
    i += 1
#Qs 2
i = 100
while i >=1 :
    print(i)
    i-=1

#QS 3
n = int(input("enter number:"))
i = 1
while i <=10:
    print(n*i)
    i += 1

#Qs 4
nums = [1,4,9,16,25,36,49,64,81,100]
idx = 0
while idx < len(nums):
    print(nums[idx])
    idx += 1

nums = (1,4,9,16,25,36,49,64,81,100)
x = 64
i = 0
while i < len(nums):
    if(nums[i] == x):
        print("found at idx",i)
    else:
        print("finding..")
    i += 1

nums = [1,4,9,16,25,36,49,64,81]
for val in nums:
    print(val)

nums = [1,4,9,16,25,36,49,64,81,36]
x = 36
idx = 0
for val in nums:
    if(val == x):
        print("x found at idx",idx)
        break
    idx += 1


for i in range(100,0,-1):
    print(i)

n = int(input("enter number:"))
for i in range(1,11):
    print(n* i)

n = 5
fact = 1
i = 1
while i <= n:
    fact*=i
    i += 1

print("factorial =",fact)  

n =  5
fact = 1

for i in range(1,n+1):
    fact*=i

print("factorial =",fact)