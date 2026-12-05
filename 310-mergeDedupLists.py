"""
Combine Lists Without Duplicates

Problem Statement

Write a function combine_lists(list1, list2) that returns a new list containing all elements from both input lists, but with no duplicate values.

Requirements

    The function should take two lists as arguments.

    Return a new list with all elements from both lists, but no duplicates.

    The order of elements should be preserved as much as possible.
    
"""

def combine_lists(list1, list2):
    print(list1)
    print(list2)
    # combine both lists.
    combined = list1 + list2
    # Initialize a set to keep track of seen elements
    seen = set()
    # Initialize a list to store the result
    result = []
    for value in combined:
        if value not in seen: # if value is not already in the seen set, add the value to the seen set and append it to the result list
            seen.add(value)
            result.append(value)
    return result