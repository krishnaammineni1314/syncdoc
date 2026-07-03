'''
#-----STRING INPUT AND OUTPUT-----
name=input("Enter your name: ")
print(name)
print(type(name))

#-----INTEGER INPUT AND OUTPUT-----
age_str=input("Enter your age: ")
age=int(age_str)#here we are converting the string input into integer input in two steps
print(age)
print(type(age))
print(type(age_str))
#-----OR-----
age=int(input("Enter your age: "))# here we are converting string input into integer input directly
print(age)
print(type(age))

#-------FLOAT INPUT AND OUTPUT----------
weight_str=input("Enter your weight in kg: ")
weight=float(weight_str)#here we are converting the string input into float input in two steps
print(weight)
print(type(weight))
print(type(weight_str))
#------OR------
weight=float(input("Enter your weight in kgs: "))# here we are converting string input into float input directly
print("your weight is: ",weight)
print(type(weight))
'''

'''
#-----EXAMPLE OF ALL THREE INPUTS AND OUTPUTS---------
name=input("Enter your name: ")
age=int(input("Enter tour age: "))
weight=float(input("Enter your weight in kgs: "))
print("My name is k",name," and my age is ",age," years and my current weight is ",weight)
'''
'''
a=input()
b=input()
print(a,b,sep=",", end="!")
'''
"""
a=[1,2,3,4,5,6]
print(*a,sep="-",end=" array printed")
#sep  function is used to seperate the elements 
#end function is used to write or prit any text at the end of the output
"""

#EXAMPLE
'''
x,y=input("enter values of a and b: ").split(",") # split function is used to split the user inputs
a=int(x)
b=int(y)
print(a+b,a-b,a*b,a//b,sep=" - ")
'''
'''
#EXAMPLE 1
#INPUT:jOHN   ,  EXP OUTPUT: Hello,John!
name=input("enter your name: ")
print("Hello",name,sep=(","),end=("!"))
'''
'''
#EXAMPLE 2
#INPUT: 5   ,  EXP OUTPUT: YOU ENTERED:5
num=int(input("Enter a num: "))
print("YOU ENTERED:",num)
'''
'''
#example 3
#input: 3.14   , Exp output: pi value is: 3.14
pi=float(input("Value of pi: "))
print("pi value is:",pi)
''' 
'''
#example 4: taking multiple inputs in single line
a,y,z=input().split(",")
x=int(a)
b=int(y)
c=int(z)
sum=x+b+c
print("Sum of three numbers: ",sum)
'''
'''
#example 5: Specifing separator in output
name,age=input("Enter name and age: ").split(".")
#we can seperate the input by using anny type of string either "." or ","
print("Name:",name,"Age:",age,sep=(","))
'''
'''
#example 6 :arithmetic oprators
inp=input("Enter values:").split(",")
a=int(inp[0])
b=int(inp[1])
print("Addition:",a+b,",Subtraction:",a-b,",Multiplication:",a*b,",Division:",a/b,sep=(""))
'''
'''
#example 7: Comparosion operator
a,b=map(int,input("Enter a and b values: ").split(","))
print("a>b: ",a>b,",a<b: ",a<b,",a==b: ",a==b,",a!=b: ",a!=b,sep=(""))
'''

#example 8: formating output using f-String
a,b=input("Enter name and age: ").split(",")
print(f"Name:{a}, Age:{b} years")