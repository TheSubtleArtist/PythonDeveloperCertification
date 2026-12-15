"""
List Element Counter

Write the logic that counts elements in a list based on multiple criteria. 
This exercise helps you practice list processing, frequency counting, and mathematical operations in Python.

Instructions

Create a function called element_counter that accepts a list of integers

Return the count of elements that satisfy ANY of these conditions:
    The number is even AND greater than 10
    The number appears more than once in the list
    The number is a perfect square (1, 4, 9, 16, 25, etc.)
Count each qualifying element individually (duplicates count separately)
"""
from math import isqrt
from collections import Counter
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s:%(message)s",
)


def element_counter(numbers):
    logging.debug("element_counter called with numbers=%r", numbers)
    if not numbers: # very the list isn't empty
        logging.debug("Input is empty; returning 0")
        return 0
    count = 0
    frequency_count=Counter(numbers)
    for number in numbers:
        evenOverTen = (number % 2 == 0) and number > 10 # set evenOverTen to True if the conditions are met
        occurrences = frequency_count[number] > 1 # set occurrences to True if there 
        perfectSquare = (number >= 0) and isqrt(number) ** 2 == number # zero MUST be considered a perfect square, must use >=
        valid = evenOverTen or occurrences or perfectSquare # set valid to true if any of the three conditiions is True

        logging.debug(
            "value=%r occurrences=%d evenOverTen=%s perfectSquare=%s valid=%s",
            number, occurrences, evenOverTen, perfectSquare, valid,
        )

        if valid:
            count += 1

    logging.debug("Returning count=%d for numbers=%r", count, numbers)
    return(count)

   


    

if __name__ == '__main__':

    test1 = [12, 4, 5, 12, 16]
    test2 = [1, 3, 5, 7]
    test3 = [2, 4, 6, 8]
    test4 = [14, 14, 9, 25]
    test5 = []
    test6 = [0]

    print(element_counter(test6))