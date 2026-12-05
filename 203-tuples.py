# Assignment 3:
"""
There is a list shown below titled original_list.

Using only what you've learned so far in the course,
write code to create a new list that contains the tuple sorted.

IMPORTANT: you must do this programmatically! Don't just
      hard code a new list with the values rearranged.
"""

original_list = ['cup', 'cereal', 'milk', (8, 4, 3)]
new_list = original_list.copy()  # Create a copy of the original list to avoid modifying it directly

short_list = tuple(sorted(new_list[3]))  # Sort the tuple at index 3 of new_list

print(short_list)  # Output the sorted tuple

new_list[3] = short_list  # Replace the original tuple with the sorted tuple

print(new_list)
