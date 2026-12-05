"""
List Iteration — Sum and Average

Write a function that takes a list of numbers and performs the following tasks:

    Iterates through the list and prints each number on a separate line.

    Calculates the sum of all the numbers in the list and prints it in the format Sum: <sum>.

    Calculates the average of the numbers and prints it in the format Average: <average>.

The function should handle any list of numbers (integers or floats) and print the results in the specified format.

Requirements

    Print each number in the list.

    Print the sum and average.
"""
source = [10, 20, 30, 40, 50]

def sum_and_average(numbers):
    # Print each number in the list
    for number in numbers:
        print(number)
    
    # Calculate the sum of the numbers
    total_sum = sum(numbers)
    print(f"Sum: {total_sum}")
    
    # Calculate the average of the numbers
    if len(numbers) > 0:
        average = total_sum / len(numbers)
        print(f"Average: {average}")
    else:
        print("Average: N/A (empty list)")

sum_and_average(source)