'''
#Example 1: Count digits of a number
n=int(input("Enter a number: "))
n=abs(n)
c=0
while n > 0:
    r=n%10
    c += 1
    n=n//10
print(f"Count of digits in given number is : {c}")
'''

'''
#Example 2: Reverse of a number 
N=int(input("Enter a number: "))
N=abs(N)
rev = 0
while N > 0 :
    r=N%10
    rev= (rev * 10) + r
    N=N//10
print(f"Reverse of given number is : {rev}")
'''

'''
#Example 3: 
N=int(input("Enter a number: "))
N=abs(N)
orginal = N
rev = 0
while N > 0 :
    r=N%10
    rev= (rev * 10) + r
    N=N//10
if orginal == rev :
    print("Given number is palindrome")
else:
    print("Not a palindrome")
'''

'''
#Example 4: Amstrong number
n=int(input("Enter a number: "))
n=abs(n)
orginal = n
c=0
a=0
p=n
while n > 0:
    r=n%10
    c+=1
    n=n//10
while orginal > 0:
    r= orginal%10
    a=a+(r**c)
    orginal=orginal//10
print(a)
if p == a: 
    print("Given number is a amstrong number")
else:
    print("Not a amstrong number")
'''

'''
#Example 5: prime numbers-
n=int(input("Enter a number: "))
c=0
for i in range(1,n+1):
    if n % i == 0:
        c += 1
if c == 2:
    print("Given number is a prime number")
else:
    print("Given number is not a prime number")
'''

'''
#Examplle 6: fibonacii seris 
n=int(input("Enter a number: "))
a=0
b=1
for i in range(1,n+1):
    print(a,end=" ")
    c=a+b
    a=b
    b=c
print("Fibonacii seris printed !!!!!")
'''

'''
#example 7: prefect number
n=int(input("Enter a number: "))
n=abs(n)
orginal =n
s=0
for i in range(1,n):
    if n % i == 0:
        s=s+i
if orginal == s:
    print("Given number is a prefect number")
else:
    print("Given number is not a prefect number")
'''

'''
#example 8: Strong number
n = int(input("Enter a number: "))
n = abs(n)
s = 0
orginal = n
while n > 0:
    r = n % 10
    i = 1
    f = 1
    while i <= r:
        f = f * i
        i += 1
    s = s + f
    n = n // 10
if orginal == s:
    print("Given number is a strong number")
else:
    print("Given number is not a strong number")
'''

'''
#example 9: 🎯 Print all factors of a number
n=int(input("Enter a number: "))
n=abs(n)

for i in range (1,n+1):
    if n % i ==0:
        print(i,end=" ")
print()
'''

'''
#Example 10: 🎯 Solve "Largest Digit in a Number"
n=int(input("Enter a nummber: "))
n=abs(n)
max = 0
while n > 0:
    r=n%10
    if r > max:
        max = r
    n=n//10
print(f"Max number in the given digits is : {max}")
'''

'''
#exaple 11: Smallest digit in a number
n=int(input("Enter a nummber: "))
n=abs(n)
min_value=n
while n > 0:
    r=n%10
    if r < min_value:
        min_value = r
    n=n//10
print(f"Max number in the given digits is : {min_value}")
'''

'''
#Example 12: 🎯 Next Problem: Print All Prime Numbers from 1 to N
n=int(input("Enter a number: "))
for i in range (1,n+1):
    c=0
    for j in range (1,n+1):
        if i>=j:
          if i % j == 0 :
            c+=1
    if c == 2:
                print(i)
print()
'''

'''
#Example 13:🎯 Print All Armstrong Numbers from 1 to N
n = int(input("Enter a number: "))
n = abs(n)
print(f"Armstrong numbers up to {n}:")
# Loop through every number from 1 up to n
for i in range(1, n + 1):
    # Step 1: Count the number of digits in 'i'
    temp = i
    c = 0
    while temp > 0:
        c += 1
        temp = temp // 10
        
    # Step 2: Calculate the sum of digits raised to the power of 'c'
    temp = i
    a = 0
    while temp > 0:
        r = temp % 10
        a = a + (r ** c)
        temp = temp // 10
        
    # Step 3: Check if the sum matches the current number 'i'
    if a == i:
        print(i, end=" ")
print()  # Newline for clean output
'''

'''
#Example 14:- PATTERN PRINTING
n=int(input("Enter a number: "))
for i in range (1,n+1):
    for j in range (1,i+1):
        print("* ",end=" ")
    print()
'''

'''
#example 15:-
n=int(input("Enter a number:- "))
for i in range (1,n+1):
    for j in range (i,n+1):
        print("* ",end="")
    print()
    '''


'''
#Example 16:-
n=int(input("Enter a number: "))
for i in range (1,n+1):
    for j in range(1,i+1):
        print(f"{j} ",end="")
    print()
'''


#Example 17:-
n=int(input("Enter a number: "))
for i in range (1,n+1):
    for j in range(1,i+1):
        print(f"{i} ",end="")
    print()