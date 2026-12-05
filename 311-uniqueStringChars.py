"""
Split String into Unique Characters

Write a function split_chars(s) that returns a list containing each unique character from the input string, in the order they first appear.

Requirements

    The function should take a string as an argument.

    Return a list of unique characters, preserving their first appearance order.
"""

def split_chars(s):
    unique_chars = []
    for char in s:
        if char not in unique_chars:
            unique_chars.append(char)
    return unique_chars