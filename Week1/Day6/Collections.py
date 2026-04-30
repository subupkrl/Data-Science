from collections import Counter 
  
# Creating Counter from a list (sequence of items)  
print(Counter(['B','B','A','B','C','A','B','B','A','C']))
  
# Creating Counter from a dictionary
print(Counter({'A':3, 'B':5, 'C':2}))
  
# Creating Counter using keyword arguments
print(Counter(A=3, B=5, C=2))


from collections import OrderedDict 
print("This is a Dict:\n") 
d = {} 
d['a'] = 1
d['b'] = 2
d['c'] = 3
d['d'] = 4
  
for key, value in d.items(): 
    print(key, value) 
  
print("\nThis is an Ordered Dict:\n") 
od = OrderedDict() 
od['a'] = 1
od['b'] = 2
od['c'] = 3
od['d'] = 4
  
for key, value in od.items(): 
    print(key, value)
    
    

from collections import OrderedDict 
od = OrderedDict() 
od['a'] = 1
od['b'] = 2
od['c'] = 3
od['d'] = 4
  
print('Before Deleting')
for key, value in od.items(): 
    print(key, value) 
    
# deleting element
od.pop('a')

# Re-inserting the same
od['a'] = 1

print('\nAfter re-inserting')
for key, value in od.items(): 
    print(key, value)
    

from collections import defaultdict 

# Creating a defaultdict with default value of 0 (int)
d = defaultdict(int) 
L = [1, 2, 3, 4, 2, 4, 1, 2] 

# Counting occurrences of each element in the list
for i in L: 
    d[i] += 1  # No need to check key existence; default is 0

print(d)


from collections import defaultdict 
  
# Defining a dict 
d = defaultdict(list) 
  
for i in range(5): 
    d[i].append(i) 
      
print("Dictionary with values as list:") 
print(d)


from collections import ChainMap 
   
d1 = {'a': 1, 'b': 2}
d2 = {'c': 3, 'd': 4}
d3 = {'e': 5, 'f': 6}

# Defining the chainmap 
c = ChainMap(d1, d2, d3) 
print(c)


from collections import ChainMap 
d1 = {'a': 1, 'b': 2}
d2 = {'c': 3, 'd': 4}
d3 = {'e': 5, 'f': 6}

# Defining the chainmap 
c = ChainMap(d1, d2, d3) 
   
# Accessing Values using key name
print(c['a'])

# Accessing values using values()
print(c.values())

# Accessing keys using keys()
print(c.keys())


import collections 
  
# initializing dictionaries 
dic1 = { 'a' : 1, 'b' : 2 } 
dic2 = { 'b' : 3, 'c' : 4 } 
dic3 = { 'f' : 5 } 
  
# initializing ChainMap 
chain = collections.ChainMap(dic1, dic2) 
  
# printing chainMap 
print ("All the ChainMap contents are: ") 
print (chain) 
  
# using new_child() to add new dictionary 
chain1 = chain.new_child(dic3) 
  
# printing chainMap
print ("Displaying new ChainMap : ") 
print (chain1)


from collections import namedtuple
  
# Declaring namedtuple() 
Student = namedtuple('Student',['name','age','DOB']) 
  
# Adding values 
S = Student('Nandini','19','2541997') 
  
# Access using index 
print ("The Student age using index is : ",end ="") 
print (S[1]) 
  
# Access using name  
print ("The Student name using keyname is : ",end ="") 
print (S.name)


from collections import namedtuple
  
# Declaring namedtuple() 
Student = namedtuple('Student',['name','age','DOB']) 
  
# Adding values 
S = Student('Nandini','19','2541997') 
  
# initializing iterable  
li = ['Manjeet', '19', '411997' ] 
  
# initializing dict 
di = { 'name' : "Nikhil", 'age' : 19 , 'DOB' : '1391997' } 
  
# using _make() to return namedtuple() 
print ("The namedtuple instance using iterable is  : ") 
print (Student._make(li)) 
  
# using _asdict() to return an OrderedDict() 
print ("The OrderedDict instance using namedtuple is  : ") 
print (S._asdict())


from collections import deque
  
# Declaring deque
queue = deque(['name','age','DOB']) 
print(queue)


from collections import deque 
  
# Initializing deque with initial values
de = deque([1, 2, 3]) 
  
# Append 4 to the right end of deque
de.append(4) 
  
# Print deque after appending to the right
print("The deque after appending at right is :") 
print(de) 
  
# Append 6 to the left end of deque
de.appendleft(6) 
  
# Print deque after appending to the left
print("The deque after appending at left is :") 
print(de)


from collections import deque

# Initialize deque with initial values
de = deque([6, 1, 2, 3, 4])

# Delete element from the right end (removes 4)
de.pop()

# Print deque after deletion from the right
print("The deque after deleting from right is :") 
print(de)

# Delete element from the left end (removes 6)
de.popleft()

# Print deque after deletion from the left
print("The deque after deleting from left is :") 
print(de)


from collections import UserDict 

# Creating a dictionary where deletion is not allowed
class MyDict(UserDict): 
      
    # Prevents using 'del' on dictionary
    def __del__(self): 
        raise RuntimeError("Deletion not allowed") 
          
    # Prevents using pop() on dictionary
    def pop(self, s=None): 
        raise RuntimeError("Deletion not allowed") 
          
    # Prevents using popitem() on dictionary
    def popitem(self, s=None): 
        raise RuntimeError("Deletion not allowed") 
      
# Create an instance of MyDict
d = MyDict({'a': 1, 'b': 2, 'c': 3})
# d.pop(1)


from collections import UserList 

# Creating a list where deletion is not allowed
class MyList(UserList): 
      
    # Prevents using remove() on list
    def remove(self, s=None): 
        raise RuntimeError("Deletion not allowed") 
          
    # Prevents using pop() on list
    def pop(self, s=None): 
        raise RuntimeError("Deletion not allowed") 
      
# Create an instance of MyList
L = MyList([1, 2, 3, 4]) 
print("Original List") 

# Append 5 to the list
L.append(5) 
print("After Insertion") 
print(L) 
# Attempt to remove an item (will raise error)
# L.remove()


from collections import UserString 
   
# Creating a Mutable String 
class Mystring(UserString): 
      
    # Function to append to string
    def append(self, s): 
        self.data += s 
          
    # Function to remove from string 
    def remove(self, s): 
        self.data = self.data.replace(s, "") 
      
# Driver's code 
s1 = Mystring("Geeks") 
print("Original String:", s1.data) 
  
# Appending to string 
s1.append("s") 
print("String After Appending:", s1.data) 
  
# Removing from string 
s1.remove("e") 
print("String after Removing:", s1.data)

from collections import deque
queue = deque(['name','age','DOB'])
print(queue)