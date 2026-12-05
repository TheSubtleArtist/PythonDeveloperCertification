# Assignment 4:
"""
In the list shown below, replace the letter m with the letter x
and replace the word TV with the word television. Then print my_list.
"""

my_list = [(1, 2), (3, 4), (['c', 'd', 'a', 'm'], [3, 9, 4, 12], 4), 'TV', 42]

new_letter = 'x'
new_word = 'television'

my_list[2][0][3] = new_letter
my_list[3] = new_word
print(my_list)