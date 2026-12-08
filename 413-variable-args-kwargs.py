"""
Personal Info Management 1

Problem Statement
Write a function create_person(*args) that manages personal details. 
This function should accept a variable number of arguments using *args and return a dictionary containing the personal details. 
The function should be flexible, allowing for one, two, or three positional arguments.

Function Requirements

    If one argument is passed, the function should return a dictionary containing the name attribute.
    If two arguments are passed, the function should return a dictionary containing both name and age.
    If three arguments are passed, the function should return a dictionary containing name, age, and address.
    If the number of arguments passed is not one, two, or three, the function should raise an IndexError.
"""

def create_person(*args):
    person_keys=('name', 'age', 'address')
    if len(args) == 1:
        # use of "None" creats a consistent shape to the dictonary
        # use of "None" distinguishes between an empty string (which is a value) and nothing provided
        # use of "None" improves conversion of data into another format (JSON)
        return {person_keys[0]: args[0], person_keys[1]: None, person_keys[2]: None}
    elif len(args) == 2:
        return {person_keys[0]: args[0], person_keys[1]: args[1], person_keys[2]: None}
    elif len(args) == 3:
        return {person_keys[0]: args[0], person_keys[1]: args[1], person_keys[2]:args[2]}
    else:
        raise IndexError("Expected 1, 2, or 3 personnel attributes")



