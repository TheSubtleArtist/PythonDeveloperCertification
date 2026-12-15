"""
Time Calculator

Create a function that adds two time periods and formats the result properly. 
This exercise helps you practice time arithmetic, input validation, and string formatting in Python.

Instructions
    Create a function called time_calculator that accepts 4 parameters: hours1, minutes1, hours2, minutes2 (all integers)
    Add the two time periods and return result as "H:MM" format
    Handle minute overflow (convert excess minutes to hours)
    Handle 24-hour wrap-around (show only hours within 24-hour period)
    Return "Invalid" for negative inputs or minutes >= 60
"""

def time_calculator(hours1, minutes1, hours2, minutes2):

    values = (hours1, minutes1, hours2, minutes2)
    if not all(type(value) is int and value >= 0 and value <= 60 for value in values):
        return("Invalid")


    total_minutes = (hours1 * 60 + minutes1) + (hours2 * 60 + minutes2) # simplify into only minutes

    total_minutes %= 24 * 60 # This wraps to a 24-hour clock

    final_hour, final_minute = divmod(total_minutes, 60) # assign the values of the divmod tuple to the final hour and minutes

    final_time = f"{final_hour}:{final_minute:02d}"

    return(final_time)

if __name__ == '__main__':

    test1 = time_calculator(2, 30, 1, 45)   # Returns: "4:15"
    test2 = time_calculator(1, 50, 0, 30)   # Returns: "2:20"
    test3 = time_calculator(12, 45, 15, 30) # Returns: "4:15" (28h15m -> 4h15m after 24h wrap)
    test4 = time_calculator(23, 30, 2, 45)  # Returns: "2:15" (26h15m -> 2h15m after 24h wrap)
    test5 = time_calculator(-1, 30, 2, 15)  # Returns: "Invalid" (negative hours)
    test6 = time_calculator(2, 75, 1, 30)   # Returns: "Invalid" (minutes >= 60)
    test7 = time_calculator(0, 0, 0, 0)     # Returns: "0:00"

    print("test1: ", test1)
    print("test2: ", test2)
    print("test3: ", test3)
    print("test4: ", test4)
    print("test5: ", test5)
    print("test6: ", test6)
    print("test7: ", test7)
