"""
Multi Combine List and String

Write a function multi_combine(lst, s) that returns a merged list containing:

    All elements from the input list

    Each unique word in the string (split by spaces, in order)

    Each unique character in the string (in order of appearance, even if already present as a word)

Requirements

    The function should take a list and a string as arguments.

    Return a list as described above.

    Words and unique characters from the string should not duplicate each other in their own group, but characters may duplicate words.

    exclude punctuation and special characters from the unique characters list.
"""


import string


def multi_combine(my_list, my_string):
    # Start with the elements from the input list
    result = my_list.copy()
    
    # Split the string into words
    words = my_string.split()
    
    # Initialize sets to keep track of seen words and characters
    seen_words = set()
    seen_chars = set()
    
    # Identify unique words and add them to the result list
    for word in words:
        if word not in seen_words:
            seen_words.add(word)
            result.append(word)
    
    # Identify unique characters and add them to the result list
    for char in my_string:
        if char not in seen_chars and char.isalnum():
            seen_chars.add(char)
            result.append(char)
    
    return result   