x=5
x=x+1
print(x)

x=10
y=3.0
result = x/y
print(result)

def add(a,b=5):
    return a+b

print(add(3))


lst = [1,2,3,4]
lst[1:3]=[5,6]
print(lst)

d={'a':1,'b':2}
d['c']=d.get('b')
print(d)

print([x**2 for x in range(5)if x%2 ==0])


try:
    x=1/0
except ZeroDivisionError as e:
    print('Caught an error:',e)
   

class Animal:
    def __init__(self,name):
        self.name = name
    def speak(self):
        return 'i am an animal'
    
class Dog(Animal):
    def speak(self):
        return f'I am {self.name} and I bark!'
    
d = Dog('Tommy')
print(d.speak())    
