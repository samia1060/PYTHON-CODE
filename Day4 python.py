#Dictionary
""""
info = {
    "key": "value",
    "name": "Samia",
    "learning": "python",
    "age": 23,
    "is_adult": True,
    "marks": 85.9,
    "subjects": ["python", "java", "c++"],
    "topic": ("dictionary", "set")
}
null_dict={}
null_dict["name"]="ALI"
print(null_dict)

"""


#nested dictionary
""""
student={
    "name":"Siam Ahmed",
    "subject":{
        "math":90,
        "phy":95,
        "chem":87
         }
}

print(student["name2"])#error
print(student.get("name2"))#none
"""



"""
#print(student["subject"]["chem"]) 

#print((list(student.keys())) )# show all keys
#print(len(student))

#print((list(student.values())) )# show all values

#print((list(student.items())) ) # return all key & value in pairs
"""
#pairs=list(student.items())
#print(pairs[1])
""

"""
student = {
    "name": "Siam Ahmed",
    "subject": {
        "math": 90,
        "phy": 95,
        "chem": 87
    }
}

new_dict={"name": "TULTUL"}
student.update(new_dict)

print(student)
"""


############SET#######
"""
collection={"tonny" ,1,2,3,4,"ali" ,"ali",2}

print(len(collection))# ignore duplicate value

collection=set()#empty set

print(type(collection))


collection={"hello","apna college","world","ice cream"}
print(collection.pop())
print(collection.pop()) #pop method



set1={1,2,3}
set2={2,3,4}

#print(set1.union(set2)) #union
print(set1.intersection(set2))
print(set1)
print(set2)


######practice########


dictionary={
    "cat":"a small animal",
    "table":["a piece of furniture","list of facts & figure"]

}
print(dictionary)


#practice2
subject={
    "python","java","c++","python","javascript","java","python","java","c++","c"
}
print(len(subject))

"""

#practice3

marks={}

x=int(input("enter phy : "))
marks.update({"phy ": x})

x=int(input("enter math : "))
marks.update({"math ": x})

x=int(input("enter bio : "))
marks.update({"bio ": x})

print(marks)
