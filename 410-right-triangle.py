

"""
Assignment Description:

The purpose of this assignment is to provide a practical exposure to Python loops and string manipulation.


Task:

Create a Python script that takes an integer input n and then prints a right-angled triangle of $ symbols of height n.


Requirements:

1. Your program should accept an integer input from the user.

2. If the input is not an integer or if it is less than 1, your program should display a message asking for a valid integer input greater than 0.

3. Your program should use loops to generate the triangle pattern.

4. Create a function create_triangle(n) to generate the triangle pattern.


Deliverables:

triangle_pattern.py - The source code of the Python script which accepts an integer input and generates the triangle pattern.

"""

def print_triangle(integer=25):
    for i in range(integer):
        print('$' * (i+1))



if __name__ == '__main__':

    flag = 0

    while flag == 0:    
        user_input = input("Please enter and integer or 0 to exit: ")

        try:
            range_num = int(user_input)
            flag = 1
        except ValueError:
            print("Input is not an integer. Please try again")

    if range_num == 0:
        exit()
    else:
        print_triangle(range_num)




