# TypeError
# These errors occur when you are using the wrong data type. e.g. len(12345)

# Because you can only give the len() function Strings, it will refuse to work and give you a TypeError if you give it a number (Integer).

# PAUSE 1. Fix the len() function so it has no more warnings or errors.
# Type Checking
# You can check the data type of any value or variable in python using the type() function.

# print(type("abc")) #will give you <class 'str'>

# print(type(len("12345")))

# Write out 4 type checks to print all 4 data types

# print(type("12345"))

# print(type(12345))

# print(type(123.5))

# print(type(True))


# PAUSE 3. Make this line of code run without errors
value = input("Enter your name: ")
length = str(len(value))

print("Number of letters in your name:"  + length)