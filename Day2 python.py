#string
"""""
str1="i am a student.\tmy dept is cs."
print(str1)
"""

#concatination & length
"""
str1= "Hot" 
len1=len(str1)
str2="Coffe"
len2=len(str2)

final_string=str1+str2
final_len=str1+ " "+ str2
print(final_string)

print(len(final_len))
"""


#indexing
"""
str="Hot Coffee"

print(str[5])
"""

#slicing
"""
str="Hotcoffee"
print(str[5:])


str="AppleJuice"
print(str[-5:])
"""

#Function
"""
str="I'm studing python"
print(str.endswith("py"))
"""
"""
str="i'm a student of cs dept"

print(str.replace("cs","eee"))"""

"""
str="i'm a student of cs dept"
print(str.find("o"))

str="i'm a student of cs dept"
print=(str.count("e"))

"""

#practice
"""
name=str(input("Enter first name : "))
print("length of your name :",len(name))

str="I,m a student og cse dept"
print(str.count("s"))
"""

#condition
"""
light="pink"

if(light== "red"):
    print("stop")
elif(light== "green"):  
    print("go") 
elif(light== "yellow"):
    print("wait")
else:
    print("light is broken")




num=5
if(num>2):
    print("grater than 2")
elif(num<8):
    print("grater than 8")
    

age=15

if(age>=18):
    print("can vote")#indentation
else:
    print("Can't vote")
  

marks=87

if(marks>=90):
    print("Grade is : A")
elif(marks>=80 and 90>marks):
    print("Grade is : B")
elif(marks>=70 and 80>marks):
    print("Grade is : C")
elif(marks>70):
    print("Grade= D")
 

marks=int(input("Enter student marks: "))

if(marks>=90):
    Grade="A"
elif(marks>=80 and 90>marks):
     Grade="B"
elif(marks>=70 and 80>marks):
     Grade="c"
else:
       Grade="D"
print("Student grade :",Grade)



#Nesting

age=15

if(age>=18):
    if(age>=50):
        print("Can drive")

    else:
        print("can walk")
else:
    print("can't vote")
     """

#practice
"""
num=int(input("Enter a num: "))
rem=num%2
if(rem==0):
   print("EVEN")
else:
   print("ODD")
    """

"""
a=int(input("Enter first num: "))
b=int(input("Enter second num: "))
c=int(input("Enter third num: "))

if(a>=b and a>=c ):
    print("First num is greatest")
elif(b>=c):
    print("Second num is greatest")
else:
    print("Third num is greatest")
"""


num=int(input("Enter a num:"))
rem =num%7

if(rem==0):
    print("This num is multiple of 7")
else:
    print("This num is not multiple of 7")