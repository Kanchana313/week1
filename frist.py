# name=input ("enetre you name")
# age=int(intput("enter you age"))
# gender=input("enter gender:")/

# name = input("Enter your name: ")
# age = int(input("Enter your age: "))
# gender = input("Enter your gender: ")
# city = input("Enter your city: ")
# course = input("Enter your course: ")
# mobile = input("Enter your mobile number: ")
# height = float(input("Enter your height: "))
# is_student = True

# # Display Personal Details

# print("\n----- PERSONAL DETAILS -----")

# print("Name:", name)
# print("Age:", age)
# print("Gender:", gender)
# print("City:", city)
# print("Course:", course)
# print("Mobile Number:", mobile)
# print("Height:", height)
# print("Student Status:", is_student)





# name=input("enter you name:")
# age=input("enter you age")
# print("Name:",name)
# print("Age:",age+1)
# name, age, city = "Ravi", 20, "Kakinada"

# print(name,age,city)
# Simple assignments and printing
# x = 5
# y = "john"
# print(x)   
# print(y)
# Reassigning a variable to a new value (and different type)
# x = 4
# x = "ram"
# print(x)
# Assign one value to multiple variables
# x = y = z = "orange"   
# print(y)   

# Assigning multiple values to one variable creates a tuple
# x = "ram", "Banti", "Chanti"  
# print(x)

# Assign multiple values to multiple variables (unpacking)
# x, y, z = "ram", "Banti", "Chanti"
# print(x)   
# print(z)   

# String concatenation (joining strings)
# x = "Hello"
# y = "World"
# z = x + y
# print(z)                 # HelloWorld


# Mixing string + number (TypeError if added directly)
# x = "Hello"
# y = 2
# z = x + y   
# z = x + str(y)  
# print(z)               


# Using formatted strings (recommended)
# print(f"Answer is: {x}{y}")         
# print(f"Answer with space: {x} {y}")

# To know the address (memory id) of a variable
# a = 10
# b = 10
# print(id(a))  # often same for small integers (cached by Python)
# print(id(b))
# name = "Rama Krishna"
# age = 29
# print(My name is, name, and my age is, age)
# name = "Rama Krishna"
# age = 29
# print("My name is %s and my age is %d" % (name, age))
# name = "Rama Krishna"
# age = 29
# print("My name is {} and my age is {}".format(name, age))
# course = "Python"
# price = 2.99
# print("My course is {} and the price is ${price:.1f}".format(course, price=price))
# if 5 < 2:
#     print("This is if")
# if 5 < 2:
#     print("This is if")
# else:
#     print("This is else")
# a = int(input("Enter a value: "))
# b = int(input("Enter b value: "))
# c = int(input("Enter c value: "))

# if a > b and a > c:
#     print("a is big")

# if b > a and b > c:
#     print("b is big")

# if c > a and c > b:
#     print("c is big")
# a = 2
# b = 330
# print("A") if a > b else print("B")
# x = ["apple", "banana"]
# y = ["apple", "banana"]
# z = x

# print(x is z)
# print(x is y)
# print(x == y)
# a = 10    # 1010
# b = 7     # 0111

# print(a & b)   
# print(a | b)   
# print(a ^ b) 
# names = ["Ravi", "Sita", "Kiran", "Kanchana"]

# print("Ravi" in names)
# print("Ram" in names)
# while True:
#     print("This is Loop")
#     break  # added to stop infinite loop
# i = 1
# while i <= 10:
#     print(i)
#     i += 1
# i = 1
# while i < 10:
#     print("*", end=' ')
#     i += 1
# i = 1
# n = int(input("Enter n Value: "))
# while i <= 10:
#     print(f"{n} X {i} = {n * i}")
#     i += 1
# n = int(input("Enter a number: "))
# for i in range(n):
#     print(i)
# for i in "Rama Krishna":
#     print(i)
# fruits = ["apple", "banana", "cherry"]
# for x in fruits:
#     print(x)
# num = int(input("Enter a number: "))

# if num > 0:
#     print("Positive Number")
# elif num < 0:
#     print("Negative Number")
# else:
#     print("Zero")
# for i in "PYTHON":
#     if i == "T":
#         break
#     print(i)
# while True:
#     print("This is Loop")
#     break  # added to stop infinite loop
# for i in range(3):
#     print(i)
# else:
#     print("Done")
# i = 10

# while True:
#     print("Hello")

#     if i < 5:
#         break
#     else:
#         break
# while False:
#     print("This is Loop flase ")
#     break  # added to stop infinite loop
# while False:
#     print("This will not run")
#     break
# else:
#     print("Else block executed because condition is False")
# def login():
#     pass

# print("Login Page")
# while True:
#     print("This is Loop")
#     break  # added to stop infinite loop
# while True:
#     print("This will not run")
#     break
# else:
#     print("Else block executed because condition is False")
# for num in range(10):
#     print(num)
# for i in range(5):
#     if i == 2:
#      print(i)
#     else:
#      print("Done")
# lst = [10, 20, 30]
# # n = len(lst)
# for i in range(n):
#     print(f"{lst[i]} is present at index {i}/{i-n}")

# last = lst.pop()    # last element
# third = lst.pop(2)
# lst = [1, 2, 3]

# # 1. append() - Adds one element at the end
# lst.append(4)
# print("After append:", lst)
# # Output: [1, 2, 3, 4]


# # 2. extend() - Adds multiple elements to the list
# lst.extend([5, 6])
# print("After extend:", lst)
# # Output: [1, 2, 3, 4, 5, 6]


# # 3. pop() - Removes and returns an element by index
# last = lst.pop()       # Removes the last element
# third = lst.pop(2)     # Removes the element at index 2

# print("Last element:", last)
# print("Third element:", third)
# print("After pop:", lst)


# # 4. remove() - Removes the first occurrence of a value
# lst.remove(2)
# print("After remove:", lst)


# # 5. index() - Returns the index of a value
# idx = lst.index(3)
# print("Index of 3:", idx)


# # 6. count() - Counts how many times a value occurs
# cnt = lst.count(10)
# print("Count of 10:", cnt)


# # 7. clear() - Removes all elements from the list
# lst.clear()
# print("After clear:", lst)
# # Output: []


# # 8. copy() - Creates a shallow copy of the list
# lst = [10, 20, 30]
# l_copy = lst.copy()

# print("Original list:", lst)
# print("Copied list:", l_copy)


# # 9. sort() - Sorts the list
# lst = [8, 2, 3, 5, 8, 9]

# lst.sort()
# print("Ascending order:", lst)

# lst.sort(reverse=True)
# print("Descending order:", lst)


# # 10. reverse() - Reverses the order of elements
# lst.reverse()
# print("After reverse:", lst)


# # 11. Built-in functions
# numbers = [10, 30, 4]

# total = sum(numbers)
# length = len(numbers)
# minimum = min(numbers)
# maximum = max(numbers)

# print("Sum:", total)
# print("Length:", length)
# print("Minimum:", minimum)
# print("Maximum:", maximum)
# total = sum([1, 2, 3])
# length = len(lst)
# minimum = min([10, 30, 4])
# maximum = max([10, 30, 4])
# T6 = eval(input("Enter tuple elements: "))  # Example: [10, 20, 30]
# print(type(T6))
# print(T6)
# T1 = ()                    # Empty tuple
# T2 = (20,)                 # Single element tuple → comma is mandatory
# T3 = ("John", 102, 'USA', 10, "20")
# T4 = (1, 2, 3, 4, 5, 6)
# T5 = tuple((1, "Ram"))     # Using tuple() constructor
# print((T1))
# print((T2))
# print((T3))
# print((T4))
# print((T5))

# T8 = (40, {"name": "Ram"}, tuple((10, 20, 30)))
# T9 = 40, {"name": "Ram"}, "Raj", 50  # Tuple without parentheses also valid
# print(type(T8))
# print(T8)/

# x = ("apple", "banana", "cherry")
# y = list(x)
# y[1] = "kiwi"
# x = tuple(y)
# print(x)
# T6 = input("Enter tuple elements: ") # Example: [10, 20, 30]
# print(type(T6))
# print(T6)
# lst = [10, 20, 30]
# n = len(lst)
# for i in range(n):
#     print(f"{lst[i]} is present at index {i}/{i-n}")
# T6 = input("Enter tuple elements: ") # Example: [10, 20, 30]
# print(type(T6))
# print(T6)
# lst = [30, 40, 50, "Ram", 1, "Gopal", 80]
# for i in range(len(lst)):
#     if i == 2:
#         print(lst[i])   # prints element at index 2
# lst = [1, 2, 3, 4, 5, 6, 7,8]
# print(lst[1:6:2])  
# s = {}
# print(s)
# print(type(s))  # Creates a dictionary, not a set!

# # Correct way to create an empty set
# s = set()
# print(s)
# print(type(s))
# s = {10, 20, (30, 40), 50}   # Tuple allowed, list/set/dict not allowed
# print(s)
# a = 10
# b = 20
# c = 30
# d = 40
# e = "ram"
# pack = a, b, c, d, e
# print(pack)
# print(type(pack))
# s = {10, 20, 30, 40, 50}
# print(30 in s)
# print(60 not in s)
# my_set = {1, 3}
# my_set.update([2, 3, 4])
# print(my_set)

# my_set.update([4, 5], {1, 6, 8}, (9, 10))
# print(my_set)
# name = "Rama Krishna"
# s = set(name)
# print(s)
# s = {10}
# l = [20, 30]
# t = (40, 50)
# s.update(l, t)
# print(s)
# s = {10, 20, 30, 40, 50}
# s.discard(20)   # No error
# print(s)
#Python Dictionary Constructor (dict())
# my_dict = dict(name="Ravi", age=22)

# print(my_dict)
# Safe interactive creation (string keys)
# res = {}
# while True:
#     key = input("Enter the Key (or press Enter to stop): ")
#     if key == "":
#         break
#     value = input("Enter the value: ")
#     res[key] = value
def sample():
    """ The above line gives s1 data """
    s1 = "hello world"
    return s1

print(sample.__doc__)   # prints docstring
print(sample())
