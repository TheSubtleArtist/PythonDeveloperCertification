# Assignment 9




"""
We have 2 variables. fr and d. 

fr is a list of strings and 

d is a dictionary with email addresses as keys and numbers as values (numbers in string format).

Write code to replace the email address in each of the strings in the fr list with
the associated value of that email looked up from the dictionary d.

If the dictionary does not contain the email found in the list, add a new entry
in the dictionary for the email found in the fr list. 

The value for this new email key will be the next highest value number in the dictionary in string format.

Once the dictionary is populated with this new email key and a new number value,
replace that email's occurrence in the fr list with the number value.

The output of running your completed code should be the following:

Value of fr:
['199|4|11|GDSPV', '199|16|82|GDSPV', '205|12|82|GDSPV', '206|19|82|GDSPV']
Value of d:
{'7@comp1.COM': '199', '8@comp4.COM': '200', '13@comp1.COM': '205', '26@comp1.COM': '206'}

"""
# Don't manually change fr and d.

fr = [
'7@comp1.COM|4|11|GDSPV',
'7@comp1.COM|16|82|GDSPV',
'13@comp1.COM|12|82|GDSPV',
'26@comp1.COM|19|82|GDSPV'
]

d= {
'7@comp1.COM': '199',
'8@comp4.COM': '200',
'13@comp1.COM': '205'
}

# Your Code Below:
# --------------------------------------

for i in range(len(fr)):
    email = fr[i].split('|')[0]  # Use .split to extract the email from the string
    # Check if the email is in the dictionary
    if email in d:
        print(f"Email {email} found in dictionary with value {d[email]}. Replacing in fr.")
        fr[i] = fr[i].replace(email, d[email])  # Replace email string in fr with its corresponding value from the dictionary (d)
        print(f"Updated fr[{i}]: {fr[i]}")
    else:
        max_value = max(int(value) for value in d.values())# Find the next highest value in the dictionary
        new_value = str(max_value + 1) # add 1 to the max value and convert it to string
        d[email] = new_value  # Add new email and its value to the dictionary
        print(f"Email {email} not found in dictionary. Adding with value {new_value}.")
        fr[i] = fr[i].replace(email, new_value)  # Replace email with the new value




# don't change the lines below:
# --------------------------------------
print("Value of fr: ")
print(fr)
print("Value of d:")
print(d)


