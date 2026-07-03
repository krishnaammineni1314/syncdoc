"""
conditional statements are os three tyes
. if-statement
. if-else statement
. if-elif-else statement
"""

'''
#example 1-------------------------
weather=input("Enter weather condition: ")
if weather=="sunny":
    print("Nice weather to play")
    print("You can play")
elif weather=="rainy":
    print("Weather is rainy")
    print("you can play indore games")
else: 
    print("Go to sleep")
print("Code ended here!!")
'''

'''
#EExample 2: nested if statements-----
weather=input("Enter weather condition: ")
day=input("Enter day: ")
if weather=="sunny":
    if day=="morning":
        print("Morning time in sunny day is best to play")
    else:
        print("Can't play cricket except in morinig time")
elif weather == "rainy":
    if day == "afternoon":
        print("afternoon time in rainy season indore games is best")
    else:
        print("Tired to play games")
else:
    print("Go to sleep")
print("Code ended here!!")
'''

'''
#Example 3: simple calculator with two numbers--
num1=int(input("Enter num1: "))
num2=int(input("Enter num2: "))
operator=input("Enter operation: ")
if operator == '+':
    print(f"Addition of two numbers is: {num1+num2}")
elif operator == '-':
    print(f"Subtraction of two numbers: {num1-num2}")
elif operator == '*':
    print(f"Multilication of two numbers is: {num1*num2}")
elif operator == '/':
    print(f"Division of two numbers is: {num1*num2}")
else :
    print("Wrong operator entered")
    print(f"Can't perform operation with this oprator: {operator}")

print("Code ended here!!")
'''

'''
#Example 4: Check if a number is even or odd
num=int(input("Enter a number: "))
if num%2 == 0:
    print(F"{num} is an even number")
else:
    print(f"{num} is an odd number")
'''

'''
#Example 5: Check if a number is positive, negative, or zero.
num=int(input("Enter a number: "))
if num == 0:
    print(f"{num} is zero")
elif num > 0:
    print(f"{num} is a positive number")
else:
  print(f"{num} is a negative number")
'''

'''
#Example 6: Check if a year is a leap year.
year = int(input("Enter year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")
'''

'''
#example 7: Find the largest of two numbers.
num1=int(input("Enter num1: "))
num2= int(input("Enter num2:"))
if num1 > num2 :
    print(f"{num1} is greater than {num2}")
elif num1 < num2 :
    print(f"{num1} is less than {num2}")
else:
    print("Both numbers are equal")
'''

'''
#Example 8: Find the largest of three numbers.
a=int(input("Enter a value: "))
b=int(input("Enter b value: "))
c=int(input("Enter c value: "))
if a > b and a > c :
    print(f"{a} is greater number")
elif b > c:
    print(f"{b} is greater number")
elif a == b and b == c:
    print("All the three numbers are equal")
else:
    print(f"{c} is greater number")
'''

'''
#example 9: Check whether a person is eligible to vote.
age=int(input('Enter age of voter: '))
if age >= 18:
    print("Voter is elgible to vote")
else:
    print("Voter is not elgible to vote")
    '''

'''
#example 10: Find the grade based on marks.
marks=int(input("Enter marks scored by the student: "))
if marks > 90:
    print("A grade")
elif marks <=90 and marks >80:
    print("B grade")
elif marks <= 80 and marks > 70:
    print("C Grade")
elif marks <= 70 and marks >60:
    print("D grade")
else:
    print("Student failed in exam")
 '''

'''
# Example 11: Check whether a character is a vowel or consonant.
alphabet = input("Enter a alphabet: ")
alphabet = alphabet.lower()
if (alphabet == 'a') or (alphabet == 'e') or (alphabet == 'i') or (alphabet == 'o') or (alphabet == 'u'):
    print(f"{alphabet} is vowel ")
else:
    print(f"{alphabet} is consonent")

'''
'''
#Example 12: Check whether a number is divisible by both 5 and 10.
w=int(input("Enter a number: "))
if w % 5== 0 and w % 10 == 0:
    print(f"Given number {w} is divisible by both 5 and 10")
elif w % 5 == 0:
    print(f"Given number {w} is only divisible 5")
elif w % 10 == 0:
    print(f"Given number {w} is only divisible by 10")
else:
    print(f"Given number {w} is not divisible by both 5 and 10")
'''


#Example 13: heck whether a number is a three-digit number.
number=int(input("Enter a number: "))
if abs(number) > 99 and abs(number) <= 999:
    print("Given number is a three digit nnumber")
else:
    print("Give number is not a three digit number")


'''
#example 14: Find whether a number is divisible by 3, 5, both, or neither.
w=int(input("Enter a number: "))
if w % 5== 0 and w % 3 == 0:
    print(f"Given number {w} is divisible by both 5 and 3")
elif w % 5 == 0:
    print(f"Given number {w} is only divisible 5")
elif w % 3 == 0:
    print(f"Given number {w} is only divisible by 3")
else:
    print(f"Given number {w} is not divisible by both 5 and 3")
'''