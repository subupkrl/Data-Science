with open("geek.txt", "w") as file:
    file.write("Hello, Python!\n")
    file.write("File handling is easy with Python.")

print("File written successfully")


f = open("geek.txt", "r")
print(f)

file = open("geek.txt", "r")
# Perform file operations
file.close()

f = open("geek.txt", "r")
print("Filename:", f.name)
print("Mode:", f.mode)
print("Is Closed?", f.closed)

f.close()
print("Is Closed?", f.closed)


file = open("geek.txt", "r")
content = file.read()
print(content)
file.close()


with open("geek.txt", "r") as file:
    content = file.read()
    print(content)
    

try:
    file = open("geek.txt", "r")
    content = file.read()
    print(content)
finally:
    file.close()