'''
#while loop-------------
candies=int(input("Enter no of candies: "))
while candies > 0 :
    print("Distribute the candies")
    candies -= 1
print("Cnadies completed!!")
'''

'''
#for loop------------------
candies=int(input("Enter no of candies: "))
for i in range (0,candies):
    print("Distribute the candies")
print("Distribution of candies completed!")
'''

'''
#Nested loops------------
for i in range (1,8):
    for j in range(1,11):
        print(f"{i} * {j} = {i*j}",)
    print()
print("Printing tables completed!!")
'''


#================PROBLEMS ON LOOPS,STRINGS,NUMBERS,DECISION MAKING============
'''#example 1: print numbers from 1 to N using for ans while loop
N=int(input("Enter no of numbers need to be printed: "))
for i in range(1,N+1):
    print(f"{i}")
print()
i=1
while i <= N:
    print(i)
    i+=1
'''

'''
#Example 2: Calculate the sum of N natural numbers
N=int(input("Enter a number: "))
sum = 0
i=1
for i in range (1,N+1):
    sum = sum +i
print(f"Sum of {N} natural numbers is {sum}")
#----while loop-----------
while i <= N:
    sum = sum + i
    i += 1
print(f"Sum of {N} natural numbers is {sum}")
'''

'''
#example 3: Print even and odd numbers from 1 to N 
N= int(input("Enter a number: "))
for i in range (1,N+1):
    if i % 2 == 0:
        print(i)
print()
#while loop-------
i=1
while i <= N:
    if i % 2 == 0:
        print(i)
    i+=1
'''

'''
#example 4: print odd numbers from 1 to N
n=int(input("Enter a number: "))
#for loop----------
for i in range(1,n+1):
    if i %2 != 0:
        print(i)
print("Odd numbers printed!")
#while loop------
i=1
while i <= n:
    if i %2 != 0:
        print(i)
    i += 1
print("Odd numbers printed!!")
'''

'''
#example 5:Multiplication table of a number
n=int(input("Enter a number: "))
n=abs(n)
#for loop--------------
for i in range(n,n+1):
    for j in range (1,11):
        print(f"{i} * {j} = {i*j}")
    print()
#==while loop-----------
i=1
while i <= 10:
    print(f"{n} * {i} = {n*i}")
    i+=1
print()
'''

'''
#example 6: calculate the fctorial of given number:
n=int(input("Enter a number: "))
n=abs(n)
f=1
#for loop-----
for i in range(1,n+1):
    f=f*i
print(f"Factorial of given {n} is : {f}")
#while loop------
i=1
while i <= n:
    f=f*i
    i+=1
print(f"Factorial of given {n} is : {f}")
'''

'''
#example 7: Sum of digits
N=int(input("Enter a number: "))
N=abs(N)
s=0
while N > 0 :
    r=N%10
    s=s+r
    N=N//10
print(s)
'''


#Example 8: count the digits of a number
N=int(input("Enter a number: "))
N=abs(N)
s=0
while N > 0 :
    r=N%10
    s+=1
    N=N//10
print(f"No of digits in the given number is :{s}")



