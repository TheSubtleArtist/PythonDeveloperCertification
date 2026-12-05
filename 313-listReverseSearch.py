"""
Write a function get_last_list(*args) that returns the last list argument passed to it. If no lists are passed, return an empty list.

Requirements

    The function should accept any number of arguments.

    Return the last argument that is a list, or an empty list if none are lists.
"""

def get_last_list(*args):
    for arg in reversed(args): # search through the arguments in reverse order
        if isinstance(arg, list): # identify if the argument is a list
            return arg # return the first list identified (which is the last list in the original order)
        else:
            break 
    return [] # return an empty list if no lists are found