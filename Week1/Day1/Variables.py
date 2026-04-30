x = 5
name = 'Samantha'
print(x)
print(name)

#assigning values to variables
#assigning the same value
a = b = c = 100
print(a,b,c)

#assigning different values
x, y, z = 1, 2.5, "Python"
print(x,y,z)

#typecasting
s = "10"
n = int(s)

cnt = 5
f = float(cnt)

age = 25
s2 = str(age)

print(n)
print(f)
print(s2)

#getting the type of variable
n = 42
f = 3.14
s = "Hello World"
li = [1,2,3]
d = {"key":"value"}
bool = True

print(type(n))
print(type(f))
print(type(s))
print(type(li))
print(type(d))
print(type(bool))

#swapping two variables
a, b = 5, 10
a, b = b, a
print(a,b)

#counting characters in a string
word = "Python"
length = len(word)
print("Length of the word:", length)