"""
Number Range Checker

Write the logic that determines if a number meets specific range criteria. 
This exercise helps you practice conditional logic and multiple condition checking in Python.

Instructions

Create a function called range_checker that accepts 3 parameters: number, min_val, and max_val
Return True if the number satisfies ANY of the following conditions:
    The number is within the range [min_val, max_val] (inclusive), OR
    The number is exactly double the min_val, OR
    The number is exactly half the max_val
Return False otherwise
"""

def get_a_number(): 
    while True:
        try:
            a_number = int(input("Input an integer: ")) # request user input and attempt conversion to an integer
            return(a_number)
        except ValueError: 
            print("Inputs require a whole number integer. Try Again") # Inform the user of invalid input
            continue # skip the rest of the loop and return to the top of the loop

def range_checker(number, min_val, max_val):
    if min_val <= number <= max_val:
        return(True)
    elif number == (2*min_val):
        return(True)
    elif (2*number) == max_val:
        return(True)
    else:
        return(False)

if __name__ == '__main__':
    print("The Number:")
    number = get_a_number()
    print("Minimum Value:")
    min_val = get_a_number()
    print("Maximum Value:")
    max_val = get_a_number()
    print(range_checker(number, min_val, max_val))