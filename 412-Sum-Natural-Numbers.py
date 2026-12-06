"""
Write two functions, sum_with_for(n) and sum_with_while(n), that each return the sum of all numbers from 1 to n (inclusive). 
First function should use the for loop, and the Second function should use the while loop.

Requirements

    sum_with_for(n): Use a for loop to sum numbers from 1 to n.

    sum_with_while(n): Use a while loop to sum numbers from 1 to n.

    Both functions should return the sum as an integer.

    Assume n >= 1.
"""

def get_a_number(): 
    while True:
        try:
            a_number = int(input("Input and integer 1 through 100: ")) # request user input and attempt conversion to an integer
        except ValueError: 
            print("Inputs require a whole number integer between 1 and 100. Try Again") # Inform the user of invalid input
            continue # skip the rest of the loop and return to the top of the loop
        if 0 < a_number < 101: # assuming user input is an integer, validate the value is between 1 and 100
            print(f"The Number: {a_number}")
            return(a_number) # if within the acceptable values, return the character_count
        print("Inputs require a whole number integer between 1 an 100. Try Again") # inform the user of the input requriements.

def sum_with_for(n):
    natural_sum = 0
    for value in range (1, n+1):
        natural_sum += value
    return(natural_sum)

def sum_with_while(n):
    natural_sum = 0
    index = 1
    while index < (n + 1):
        natural_sum += index
        index +=  1
    return(natural_sum)


if __name__=='__main__':

    input_number = get_a_number()
    for_value = sum_with_for(input_number)
    while_value = sum_with_while(input_number)
    print(f"sum with for: {for_value}")
    print(f"sum with while: {while_value}")