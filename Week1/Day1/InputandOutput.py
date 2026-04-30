#taking input in python
name = input("Enter your name:")
print("Hello",name,"!Welcome")

#printing output using print()
print("Hello World!")

#printing variables
s = 'Brad'
print(s)

s = 'Anjelina'
age = 25
city = 'New York'
print(s,age,city)

#taking multiple input in python
x, y = input("Enter two values:").split()
print("Number of boys:",x)
print("Number of girls",y)

x,y,z = input("Enter three values:").split()
print("Total number of students:",x)
print("Number of boys is:",y)
print("Number of girls is:",z)

#change the type of input in python
#print names in python
color = input("What color is rose?:")
print(color)

#print numbers in python
n = int(input("How many roses?:"))
print(n)

#print float or decimal numbers in python
price = float(input("Price of each rose?:"))
print(price)


#find data types in python
a = 'Hello World'
b = 10
c = 11.22
d = ("Geeks","for","Geeks")
e = ["Geeks","for","Geeks"]
f = {"Geeks","for","Geeks"}

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
print(type(f))