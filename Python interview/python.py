# 🧠 TOP BASIC PYTHON INTERVIEW QUESTIONS & ANSWERS
# 1. What is Python?

# Answer:
# Python is a high-level, interpreted, object-oriented programming language known for its simplicity and readability. 
# It supports multiple programming styles like procedural, functional, and object-oriented.

# 2. What are the key features of Python?

# Answer:

# Easy to learn and read

# Interpreted and dynamically typed

# Object-Oriented

# Portable and open-source

# Huge standard library and community support

# 3. Who developed Python and when?

# Answer:
# Python was developed by Guido van Rossum in 1991.

# 4. Why is Python called an interpreted language?

# Answer:
# Because Python code is executed line by line by the Python interpreter, not compiled before running.

# 5. What are Python’s data types?

# Answer:

# int

# float

# complex

# str

# list

# tuple

# dict

# set

# bool

# NoneType

# 6. What is the difference between a list and a tuple?
# List	Tuple
# Mutable (can change)	Immutable (cannot change)
# Defined using []	Defined using ()
# 7. What is a dictionary in Python?

# Answer:
# A dictionary stores key-value pairs.

# student = {"name": "Uma", "age": 20}
# print(student["name"])  # Uma

# 8. What is a set in Python?

# Answer:
# A set is an unordered collection of unique elements.

# nums = {1, 2, 2, 3}
# print(nums)  # {1, 2, 3}

# 9. How do you take input from the user?

# Answer:

# name = input("Enter your name: ")
# print("Hello", name)

# 10. What is indentation in Python?

# Answer:
# Indentation (spaces/tabs at the beginning of a line) defines a block of code in Python. It replaces {} used in other languages.

# 11. What are conditional statements in Python?

# Answer:
# Used for decision-making:

# if x > 0:
#     print("Positive")
# elif x < 0:
#     print("Negative")
# else:
#     print("Zero")

# 12. What are loops in Python?

# Answer:
# Python supports:

# for loop → iterate over a sequence

# while loop → run while condition is True

# 13. What is the difference between break, continue, and pass?
# Keyword	Description
# break	Exits the loop
# continue	Skips to next iteration
# pass	Does nothing (placeholder)
# 14. What is a function in Python?

# Answer:
# A block of reusable code.

# def greet():
#     print("Hello!")
# greet()

# 15. What are lambda functions?

# Answer:
# One-line anonymous functions:

# square = lambda x: x*x
# print(square(4))  # 16

# 16. What are local and global variables?

# Answer:

# Local → declared inside a function

# Global → declared outside all functions

# 17. What is recursion?

# Answer:
# A function calling itself.

# def factorial(n):
#     if n == 1:
#         return 1
#     return n * factorial(n-1)

# 18. What is a module in Python?

# Answer:
# A file that contains Python code (functions, classes, variables).
# Example: import math

# 19. What is a package in Python?

# Answer:
# A collection of modules stored in a folder containing __init__.py.

# 20. What is PEP 8?

# Answer:
# PEP 8 is Python’s official style guide — it provides rules for writing clean and readable code.

# 21. What are Python libraries?

# Answer:
# Pre-written modules that perform specific tasks, e.g.:

# NumPy – numerical computing

# Pandas – data analysis

# Matplotlib – data visualization

# Requests – API calls

# 22. What is the difference between is and == operators?

# Answer:

# == → compares values

# is → compares memory addresses

# 23. What is the difference between append() and extend() in lists?
# a = [1, 2]
# a.append([3, 4])  # [1, 2, [3, 4]]
# a.extend([5, 6])  # [1, 2, [3, 4], 5, 6]

# 24. What is exception handling?

# Answer:
# Used to handle runtime errors:

# try:
#     print(10 / 0)
# except ZeroDivisionError:
#     print("Cannot divide by zero")

# 25. What is the purpose of with statement in Python?

# Answer:
# Automatically handles file closing and cleanup:

# with open("file.txt", "r") as f:
#     print(f.read())

# 26. What is the use of *args and **kwargs?

# *args → variable number of positional arguments

# **kwargs → variable number of keyword arguments

# def func(*args, **kwargs):
#     print(args)
#     print(kwargs)

# 27. What are classes and objects in Python?

# Answer:
# A class is a blueprint; an object is an instance of a class.

# class Person:
#     def __init__(self, name):
#         self.name = name

# p1 = Person("Uma")
# print(p1.name)

# 28. What is inheritance in Python?

# Answer:
# One class can inherit properties/methods from another class.

# class Parent:
#     def greet(self):
#         print("Hello from Parent")

# class Child(Parent):
#     pass

# c = Child()
# c.greet()

# 29. What is the __init__() method?

# Answer:
# It is the constructor method that initializes object variables automatically when an object is created.

# 30. What are Python’s built-in functions?

# Answer:
# Some common ones are:
# len(), sum(), min(), max(), sorted(), range(), type(), dir(), id(), help()

# 31. What are iterators in Python?

# Answer:
# Objects that can be iterated using next().

# nums = [1, 2, 3]
# it = iter(nums)
# print(next(it))  # 1

# 32. What are generators in Python?

# Answer:
# Functions that yield values one by one using yield instead of returning all at once.

# def gen():
#     for i in range(3):
#         yield i
# for i in gen():
#     print(i)

# 33. What is the difference between deep copy and shallow copy?
# Shallow Copy	Deep Copy
# Copies only references	Copies all objects
# Uses copy.copy()	Uses copy.deepcopy()
# 34. What are Python decorators?

# Answer:
# Functions that modify the behavior of another function.

# def decorator(func):
#     def wrapper():
#         print("Before")
#         func()
#         print("After")
#     return wrapper

# @decorator
# def say_hello():
#     print("Hello")

# say_hello()

# 35. What is the difference between Python and Java?

# Answer:

# Python	Java
# Interpreted	Compiled
# Dynamic typing	Static typing
# Shorter syntax	Verbose syntax
# Slower execution	Faster execution