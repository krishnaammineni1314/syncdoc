'''
#example 1:- vowel counter
vowel=input("Enter any sentence: ")
vowel=vowel.lower()
a=vowel.count('a')
e=vowel.count('e')
i=vowel.count('i')
o=vowel.count('o')
u=vowel.count('u')
print(f"No of vowels in the given input is :{a+e+i+o+u}")
'''

'''
#example 2: Grade calculator
a=int(input("Marks in Math: "))
b=int(input("Marks in science: "))
c=int(input("Marks in english: "))
print(f"Total marks: {a+b+c}")
avg_marks=float((a+b+c)/3)
print(f"Average marks: {avg_marks}")
if avg_marks > 80:
    print("Grade: A")
elif avg_marks > 70 and avg_marks < 81:
    print("Grade: B")
else:
    print("Grade: C") 
    '''


#example 3: PALINDROME
str=input("Enter a word: ")
str1=str[::-1]
if str == str1:
    print(f"{str} is palindrome")
else:
    print(f"{str} Is not a palindrome")
