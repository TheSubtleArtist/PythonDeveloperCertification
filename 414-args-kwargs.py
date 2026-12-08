"""
Problem Statement
Write a function create_person_with_details(*args, **kwargs) that manages personal details. 
This function should accept a variable number of positional arguments using *args and keyword arguments using **kwargs. 
The function should return a dictionary containing the personal details.

Function Requirements
    If one positional argument is passed, the function should return a dictionary containing only the name attribute.
    If two positional arguments are passed, the function should return a dictionary containing both name and age.
    If three positional arguments are passed, the function should return a dictionary containing name, age, and address.
    The function should also handle keyword arguments (**kwargs), allowing additional details like phone_number to be added to the dictionary.
    If the number of positional arguments passed is not one, two, or three, the function should raise an IndexError.
"""

def create_person_with_details(*args, **kwargs):
  
    person_keys = ('name', 'age', 'address')
    allowed_keys = ('name', 'age', 'address', 'phone_number')
    person_attributes = {"name": None, "age": None, "address": None}
    if len(args) == 1:
    # use of "None" creats a consistent shape to the dictonary
    # use of "None" distinguishes between an empty string (which is a value) and nothing provided
    # use of "None" improves conversion of data into another format (JSON)
        person_attributes = {person_keys[0]: args[0], person_keys[1]: None, person_keys[2]: None}
    elif len(args) == 2:
        person_attributes = {person_keys[0]: args[0], person_keys[1]: args[1], person_keys[2]: None}
    elif len(args) == 3:
        person_attributes = {person_keys[0]: args[0], person_keys[1]: args[1], person_keys[2]:args[2]}
    else:
        raise IndexError("Expected 1, 2, or 3 personnel attributes")


    person_attributes.update(
        (key, value)
        for key, value in kwargs.items() 
        if key in allowed_keys
    )


    
    return person_attributes
