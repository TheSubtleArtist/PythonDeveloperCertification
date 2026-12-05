"""
Get Second-to-Last Item from Keyword List

Write a function get_second_last_item(key, **kwargs) that returns the second-to-last item in the list specified by key in the keyword arguments. If the key is not found or the list is too short, return None.

Requirements

    The function should accept a key and any number of keyword arguments.

    Return the second-to-last item in the list specified by the key.

    If the key is not found or the list is too short, return None.
"""


def get_second_last_item(key, **kwargs):
    if key not in kwargs:
        return None

    lst = kwargs[key]
    if len(lst) < 2:
        return None

    return lst[-2]  