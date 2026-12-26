#lecture four.py

info =  {
    "key" : "value",
    "name" : "riyan",
    "learning" : ["python","gava","web schraping"],
    "age" : "15",
    "goal" : "to be a billioner",
    "is_adult" : True,
    "marks" : 94.5}
print(type(info))
print(info)

print(info["name"])
print(info["goal"])

info["name"] = "shehreen"
info["surname"] = "saeed"
print(info)

null_dict = {}
print(null_dict)


#nested dictionary
student = {
    "name" : "ali",
    "subjects" : {
        "chem" : 90,
        "phy" : 78,
        "bio" : 98
    }
}
print(student)
print(student["subjects"]["bio"])

print(len(list(student.keys())))
#print(student.keys())
#print(student.__len__())
print(list(student.values()))
print(list(student.items()))

#print(student["name2"]) #error
print(student.get("name2")) #no error -> none

new_dict = {"name":"shehreen","city":"BWP","class":"nine"}
student.update(new_dict)
print(student)

#set in python
collection = {1,2,3,4,4,4,"riyan","shehreen","balinay","hafsa"}#python ignore dublicate values
print(collection)
print(type(collection))
print(len(collection))

collection = set()
print(type(collection))

collection = set()
collection.add("shehreen")
collection.add((1,2,3,4))
collection.remove((1,2,3,4))
print(collection)
collection.clear()
print(len(collection))

collection = {"riyan","shehreeen","hafsa","balinay"}
print(collection.pop())
print(collection.pop())

set1 = {1,2,3}
set2 = {3,4,5}
print(set1.union(set2))
print(set1.intersection(set2))
