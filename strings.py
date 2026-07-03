'''
#indexing-----
str='PYTHON'
print(str[0])
print(str[-4])

name=input("Enter your name: ")
print(name[0])
print(name[-1])
'''
#----------------------------------------------------------------
'''
#String slicing : Dividing a string into parts is known as slicing
name="Michael Jackson"
print(name[1:4])
print(name[1:7:2])

#example 
s="Hello World"
print(s[1])
print(s[-1])
print(s[1:3])
print(s[1:-1])
print(s[:3])
print(s[2:])
print(s[:-1])
print(s[::2])
print(s[1::2])
print(s[::-1])
'''
#-----------------------------------
'''
#String Concatenation
#Combining of two or more strings using '+' operator is known as String Concatenation
str1="Mohan"
str2="krishna"
print(str1+" "+str2)
'''
#----------------------------------
'''
#String Methods:-
#Python providees numerous built-in methods for manpulating string

#some examples with some string methods------
name='krishna'
print(name.upper())
#Converts all letters to uppercase.
a='KRISHNA'
print(a.lower())
#Converts all letters to lowercase.
b='KRISHNA'
print(a.capitalize())
#Makes the first letter uppercase and the rest lowercase.
c='ammineni mohan krishna'
print(c.title())
#Makes the first letter of every word uppercase.
d="KrISHna"
print(d.swapcase())
#Changes uppercase to lowercase and vice versa.
e='Krishna'
print(e.find('h'))
#Returns the index of the first occurrence.
f='bananaa'
print(f.count('a'))
#Counts how many times a character appears.
g='i love java'
print(g.replace('java','python'))
#Replaces one part with another.
h=' krishna '
print(h.strip())
#Removes spaces from both ends.
print(h.lstrip())
#Removes spaces from the left side.
print(h.rstrip())
#Removes spaces from the right side.
i='apple,babana,mango'
print(i.split(","))
#Converts a string into a list.
j=['apple','banana','mango']
print(" ! ".join(j))
#Joins list items into a string.
k='Mohan'
print(k.startswith('M'))
#Checks if a string starts with something.
l='Mohan'
print(l.endswith('n'))
#Checks if a string ends with something.
m='krishna'
print(m.isalpha())
#Checks whether all characters are letters.
n='12345'
print(n.isdigit())
#Checks whether all characters are digits.
o='krishna1318'
print(o.isalnum())
#Checks whether the string contains only letters and numbers.
p='krishna'
print(p.islower())
#Checks whether all letters are lowercase.
q='KRISHNA'
print(q.isupper())
#Checks whether all letters are uppercase.
r=" krishna "
print(r.isspace())
#Checks whether the string contains only spaces.
'''

#---ESCAPE SEQUENC---------
print("Someone\'s watch  it is")
print("Hello\nworld")
print("Hello\tworld")