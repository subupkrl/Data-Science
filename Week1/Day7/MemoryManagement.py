a = [1, 2, 3]
b = a

print(id(a), id(b))   # Same ID → both point to same list

b.append(4)
print(a)


x = 10
y = x

if id(x) == id(y):
    print("x and y refer to same object")
    

x = 10
y = x
x += 1

if id(x) != id(y):
    print("x and y do not refer to the same object")
    

def func(): 
    # These variables are created in stack memory
    a = 20
    b = [] 
    c = ""