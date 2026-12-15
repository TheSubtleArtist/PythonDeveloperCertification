"""
String Pattern Matcher

Write the logic that analyzes strings to determine if they match specific patterns. 
This exercise helps you practice string manipulation, case-insensitive comparisons, and complex logical conditions in Python.

Instructions:

Create a function called pattern_matcher that accepts a string parameter

Return True if the string meets ANY of these conditions:
    Starts with "py" and ends with "on" (case-insensitive)
    Contains exactly 3 vowels (a, e, i, o, u - case-insensitive)
    Has the same first and last character (case-insensitive)
Return False otherwise
"""

def pattern_matcher(user_input_string):

    if not user_input_string: # Verify a string was givne
        return(False)
    vowel_count = sum(1 for letter in user_input_string.lower() if letter in "aeiou") # count the number of vowels
    print(vowel_count)
    print(f"first letter: {user_input_string[0]} and last letter: {user_input_string[-1]}") # print the first and last letter of the string
    if user_input_string.lower().startswith('py') and user_input_string.lower().endswith('on'): # convert to lowercase and check if starts with 'py' and ends with 'on'
        return(True)
    elif vowel_count == 3: # check if there are exactly 3 vowels
        return(True)
    elif user_input_string.lower()[0] == user_input_string.lower()[-1]: # check if first and last latter are the same
        return(True)
    else:
        return(False)

if __name__ == '__main__':

    user_input_string = input("Provide a string: ")
    print(pattern_matcher(user_input_string))

