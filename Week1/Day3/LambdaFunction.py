s1 = 'GeeksforGeeks'
s2 = lambda func: func.upper()
print(s2(s1))

#using with condition checking
n = lambda x: "Positive" if x > 0 else "Negative" if x < 0 else "Zero"
print(n(5))   
print(n(-3))  
print(n(0))


check = lambda x: "Even" if x % 2 == 0 else "Odd"
print(check(4))  
print(check(7))


#using with list comprehension
li = [lambda arg=x: arg * 10 for x in range(1, 5)]
for i in li:
    print(i())
    

#using for returning multiple results
calc = lambda x, y: (x + y, x * y)
res = calc(3, 4)
print(res)


#using with filter
n = [1, 2, 3, 4, 5, 6]
even = filter(lambda x: x % 2 == 0, n)
print(list(even))


#using with map
a = [1, 2, 3, 4]
b = map(lambda x: x * 2, a)
print(list(b))


#using with reduce
from functools import reduce
a = [1, 2, 3, 4]
b = reduce(lambda x, y: x * y, a)
print(b)


# Using lambda
sq = lambda x: x ** 2
print(sq(3))

# Using def
def sqdef(x):
    return x ** 2
print(sqdef(3))