"""
String Transformer

Write a function string_transform(s) that takes a string and returns a tuple with:

    The reversed string

    The string in uppercase

    The string with all vowels removed (a, e, i, o, u, both cases)

Function Requirements

    The function should take a single string argument.

    Return a tuple: (reversed string, uppercase string, string with vowels removed)

    Vowels to remove: a, e, i, o, u (both lowercase and uppercase)
"""

def string_transform(s):
    # Step 1: Reverse the string
    reversed_string = s[::-1]
    
    # Step 2: Convert the string to uppercase
    uppercase_string = s.upper()
    
    # Step 3: Remove all vowels from the string
    vowels = "aeiouAEIOU"
    no_vowels_string = ''.join([char for char in s if char not in vowels])
    
    # Return the results as a tuple
    return (reversed_string, uppercase_string, no_vowels_string)