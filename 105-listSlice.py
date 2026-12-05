# Assignment 5:
"""
    Given 2 variables chars and word, write code to move
    the data contained in the variable word in the exact middle of
    the characters contained in the variable chars and save this
    in a new variable called result and print it.

    NOTE: chars variable can contain any even number of characters.
          the len() function can be used to figure out the length of a string

    Example:
    ---------------
    chars = "<[<||>]>"
    word = "mirror"
    result - should contain the following string: <[<|mirror|>]>

"""
chars = "<[<||>]>"
word = "mirror"

middle_index = len(chars) // 2 # Calculate the middle index of the chars string
result = chars[:middle_index] + word + chars[middle_index:]
print(result)

