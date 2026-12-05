# Assignment 8

"""

Return the sum of the numbers in the list, except ignore sections of
numbers starting with a 7 and extending to the next 8
(every 7 will be followed by at least one 8).
Return 0 for no numbers.

EXAMPLE:
sum78([1, 2, 2]) → 5
sum78([1, 2, 2, 7, 99, 99, 8]) → 5
sum78([1, 1, 7, 8, 2]) → 4

"""

def sumNums(nums):
    total = 0
    ignore = False

    # Loop through each number in the list
    for num in nums:
        # Check if the number is 7, if so, set ignore to True
        if num == 7:
            ignore = True
        # Check if the number is 8 and ignore is True, if so, set ignore to False
        elif num == 8 and ignore:
            ignore = False
        # If ignore is False, add the number to the total
        elif not ignore:
            total += num

    return total