age = 20
if age >= 18:
    print("Eligible to vote.")
    
age = 19
if age > 18: print("Eligible to Vote.")


age = 10
if age <= 12:
    print("Travel for free.")
else:
    print("Pay for ticket.")
    

marks = 45
res = "Pass" if marks >= 40 else "Fail"
print(f"Result: {res}")


age = 25

if age <= 12:
    print("Child.")
elif age <= 19:
    print("Teenager.")
elif age <= 35:
    print("Young adult.")
else:
    print("Adult.")
    

age = 70
is_member = True

if age >= 60:
    if is_member:
        print("30% senior discount!")
    else:
        print("20% senior discount.")
else:
    print("Not eligible for a senior discount.")
    
# Assign a value based on a condition
age = 20
s = "Adult" if age >= 18 else "Minor"
print(s)


number = 2

match number:
    case 1:
        print("One")
    case 2 | 3:
        print("Two or Three")
    case _:
        print("Other number")
        
x = 4
print(id(x))
# print(id(int)(x + 'GFG'))

print(9//2)

print(10 > 5 and 5 < 3)

s = "gfg"
print(("g" or "")in s)

# i = 0
# while i < 3:
#     print(i)
#     i++
#     print(i+1)
    
print(oct(23))