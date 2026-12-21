# We've seen functions with only an execution body, functions with inputs that allow for variation in execution of the function body and now we'll see the final form of functions. Functions that can have outputs.

# PAUSE 1
# Create a function called format_name() that takes two inputs: f_name and `l_name'.

# PAUSE 2
# Use the title() function to modify the f_name and l_name parameters into Title Case.

# Syntax
# You can create a function with a body, input and output like this:

# def function_name(input_parameter):
#     <body of function that uses input_argument>
#     return output
# Print vs. Output
# Return vs. Display: The return statement is used to give back a value from a function, which can be used later, while print is used to display a value to the console only for the programmer to see.


# 1
# def format_name_1(f_name,l_name):
#     return f" {f_name} {l_name}".title()

# print(format_name_1("moHamMEd","tOsIf")) 1st way
# output = format_name_1("moHamMEd","tOsIf") 2nd Way
# print(output)

# 2
# def format_name_1(f_name,l_name):
#     return f" {f_name} {l_name}".title()
#
# def format_name_2(text):
#     return text.title()
#
# output = format_name_2(format_name_1("moHamMEd","tOsIf"))
#
# print(output)
#

