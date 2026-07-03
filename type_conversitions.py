#int to remaining datatypes--
a=10
b=float(a)
c=str(a)
d=bool(a)

#we cannot directly convert an integer into list/tuple. first we need to convert the integer into string and then we need to convert it into lsit or tuple
e=tuple(str(a))
f=list(str(a))


print(a)
print(type(a))

print(b)
print(type(b))

print(c)
print(type(c))

print(d)
print(type(d))

print(e)
print(type(e))

print(f)
print(type(f))