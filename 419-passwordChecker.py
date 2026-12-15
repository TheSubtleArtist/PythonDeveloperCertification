"""
Password Strength Checker

Create a function that evaluates password strength based on multiple criteria. 
This exercise helps you practice string analysis, character validation, and conditional logic in Python.

You must:
    Create a function called password_strength that accepts a password string
    Evaluate password based on 5 criteria: length, uppercase, lowercase, digits, special characters
    Return strength levels: "Very Strong", "Strong", "Medium", "Weak", or "Very Weak"
    Count how many criteria are met and return appropriate strength level
"""

def password_strength(password):
    score = 0
    special_characters = set("!@#$%^&*()-_+=[]/{/}|;:,.<>?")

    pass_length = len(password)
    # print(f"pass_length: {pass_length}")
    count_upper = sum(1 for each in password if each.isupper())
    # print(f"count_upper: {count_upper}")
    count_lower = sum(1 for each in password if each.islower())
    # print(f"count_lower: {count_lower}")
    count_digit = sum(1 for each in password if each.isdigit())
    # print(f"count_digit: {count_digit}")
    count_specials = sum(1 for each in password if each in special_characters)
    # print(f"count_specials: {count_specials}")

    if pass_length >= 8:
        score += 1
    if count_upper >= 1:
        score += 1
    if count_lower >= 1:
        score += 1
    if count_digit >= 1:
        score += 1
    if count_specials >= 1:
        score += 1

    if score == 5:
        return("Very Strong")
    elif score == 4:
        return("Strong")
    elif score == 3:
        return("Medium")
    elif 1 <= score <= 2:
        return ("Weak")
    else:
        return("Very Weak")
    
if __name__ == '__main__':

    test1 = password_strength("MyPass123!")    # Returns: "Very Strong" (all 5 criteria met)
    test2 = password_strength("password")      # Returns: "Weak" (only length and lowercase)
    test3 = password_strength("PASSWORD123")   # Returns: "Medium" (3 criteria: length, uppercase, digits)
    test4 = password_strength("Abc1!")         # Returns: "Strong" (4 criteria, but length < 8)
    test5 = password_strength("short")         # Returns: "Weak" (only lowercase)
    test6 = password_strength("")              # Returns: "Very Weak" (no criteria met)

    print(test1)
    print(test2)
    print(test3)
    print(test4)
    print(test5)
    print(test6)
