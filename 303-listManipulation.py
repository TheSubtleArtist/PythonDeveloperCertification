# Assignment 3:
"""
Create a function called multi_merge that takes a list and a string
as arguments.

The function is supposed to return a merged list
containing the original list argument as well as each of the words that are in
the string argument in addition to each of the characters in the string
argument as individual elements in the list.

"""

def multi_merge(list1, string1):

    # Split the string into words
    words = string1.split()
    
    # Create a list of individual characters from the string
    characters = list(string1)
    
    # Merge the original list, words, and characters into one list
    merged_list = list1 + words + characters
    
    return merged_list 
