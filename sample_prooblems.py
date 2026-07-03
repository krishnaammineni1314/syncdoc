'''
#example 1: Finding sum of two numbers
a=int(input("Enter a value: "))
b=int(input("Enter b value: "))
print(f"sum of two numbers is {a+b}")
'''
#-----------------------------------------------------------------
'''
#example 2: finding area of circle
radius=int(input("Enter radius of circle: "))
print(f"Area of circle is {3.14*radius**2}")
'''
#-----------------------------------------------------------------
'''
#example 3: Solving Quadratic Equations
"""
to solve a quadratic equation and find the roots 
the formula is (-b +- squareroot((b**2)-4*a*c))/2*a
"""
a=int(input("Enter a valus: "))
b=int(input("Enter b value: "))
c=int(input("Enter c value: "))
d= (b**2)-4*a*c

root1= (-b + (d**0.5))/2*a
root2= (-b - (d**0.5))/2*a
print(f"Roots: ({root1},{root2})")
'''
#------------------------------------------------------------------
'''
#example 4: swapping of two numbers using a temp value
a=int(input("Enter a value: "))
b=int(input("Enter b value: "))

temp =a
a=b
b=temp
print("After swapping")
print(f"a={a}")
print(f"b={b}")
'''
#-------------------------------------------------------------------
'''
#example 5: swapping of two numbers without using a temp value
a=int(input("Enter a value: "))
b=int(input("Enter b value: "))

a=a+b
b=a-b
a=a-b
print("After swapping")
print(f"a={a}")
print(f"b={b}")
'''
#-------------------------------------------------------------------
'''
#Example 6: converting temperature units
"""
formulas for converting temperature units
Fahrenheit = c + (9/5) * 32
Kelvin = 273+c
"""
celsius=int(input("Enter celsius value: "))
fahrenheit = celsius + (9/5) * 32
kelvin= float(273+celsius)

print(f"Temperature in fahrenheit:{fahrenheit}")
print(f"Temperature in kelvin:{kelvin}")
'''
#-------------------------------------------------------------------

#Example 7: basic currency converter
amount_in_usd=int(input("Enter amount: "))
exchange_rate_in_usd_to_eur=float(input("Enter exchange rate: "))
print(f"Equivalent amount in EUR: {amount_in_usd*exchange_rate_in_usd_to_eur}")
