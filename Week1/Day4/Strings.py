s1 = 'GfG'
s2 = "GfG"
print(s1)
print(s2)


s = """I am Learning
Python String on GeeksforGeeks"""
print(s)

s = '''I'm a 
Geek'''
print(s)


s = "GeeksforGeeks"
print(s[0])
print(s[4])

print(s[-10])
print(s[-5])

print(s[1:4])
print(s[:3])
print(s[3:])
print(s[::-1])


s = "G" +s[1:]
print(s)

s = "GfG"
del s


s = "hello geeks"
s1 = "H" + s[1:]                   # update first character
s2 = s.replace("geeks", "GeeksforGeeks")  # replace word
print(s1)
print(s2)


#len
s = "GeeksforGeeks"
print(len(s))

s = "Hello World"
print(s.upper())
print(s.lower())


s = "   Gfg   "
print(s.strip())    

s = "Python is fun"
print(s.replace("fun", "awesome"))


s1 = "Hello"
s2 = "World"
print(s1 + " " + s2)


s = "Hello "
print(s * 3)


#formatted strings
name = "Alice"
age = 22
print(f"Name:{name},Age:{age}")


s = "My name is {} and I am {} years old.".format("Alice", 22)
print(s)


s = "GeeksforGeeks"
print("Geeks" in s)
print("GfG" in s)