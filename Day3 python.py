#List & Tuples

"""""
marks=[94.4,85.5,74.3,88.5,75.4]
print(marks)
print(type(marks))
print(marks[1])
print(len(marks))


student=["karan",94.5,19,"Dhaka"]
print(student)
student[0]="arjun"
print(student)


list=[2,5,6,7,9,1,5]
list.sort(reverse=True)
print(list)



list=["A","C","D","B"]
list.sort()
print(list)



list=["A","C","D","B"]
list.reverse()
print(list)
"""



"""
list=[10,50,60]
list.insert(0,5)
print(list)
"""
"""
list=[10,50,60,10 ,20,60]
list.pop(2)
print(list)
"""

######Tuple##########
""""
tup=(4,5,8,6,8)
print(tup.index(5))
print(type(tup))

tup=(4,5,8,6,8)
print(tup.count(8))
print(type(tup))

"""

####practice

#wap to ask the user to enter names of their 3 favourate movies & store them in a list
"""
movie=[]
movie1=str(input("Enter 1st movie:"))
movie2=str(input("Enter 2nd movie:"))
movie3=str(input("Enter 3rd movie:"))

movie.append(movie1)
movie.append(movie2)
movie.append(movie3)
print(movie)
"""
"""
movie=[]
movie.append(input("Enter 1st movie:"))
movie.append(input("Enter 2nd movie:"))
movie.append(input("Enter 3rd movie:"))
print(movie)
"""


#wap to check if a list contains a palindrome of elements.(hint:used copy()method)
"""
list1=[1,2,3]


copy_list1=list1.copy()
copy_list1.reverse()

if(copy_list1==list1):
    print("Plindrome")
else:
    print("Not plindrome")
    """

##wap to count the number of students with the "A" grade in the following tuple
"""
tup=("C","A","B","A","D","A")
print(tup.count("A"))
 """

###store the above value in a list & sort them from "A" to "D"
grade=["C","A","B","C","D","A"]
grade.sort()
print(grade)
