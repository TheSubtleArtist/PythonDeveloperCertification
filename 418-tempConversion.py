"""
Temperature Converter

Create a function that converts temperatures between Celsius, Fahrenheit, and Kelvin scales. 
This exercise helps you practice input validation, mathematical calculations, and error handling in Python.

Instructions
    Create a function called temp_converter that accepts 3 parameters: temperature (float), from_scale (string), and to_scale (string)
    Convert temperature between Celsius (C), Fahrenheit (F), and Kelvin (K)
    Return None for invalid inputs or temperatures below absolute zero
    Handle all possible conversions between the three scales
     Return None for invalid inputs or temperatures below absolute zero
     Conversion formulas:
     C to F: (C * 9/5) + 32
     F to C: (F - 32) * 5/9
     C to K: C + 273.15
     K to C: K - 273.15
"""


def temp_converter(temperature, from_scale, to_scale):


    from math import isfinite
    # return None if 'temperature' is either a boolean or something other than int or float
    if isinstance(temperature, bool) or not isinstance(temperature, (int,float)):
        return(None)

    # return None if the number is NaN (undefined or unrepresentable). Number must be a number
    if not isfinite(temperature):
        return(None)

    # return None if type(from_scale) or type(to_scale) is other than a string
    if not isinstance(from_scale, str) or not isinstance(to_scale, str):
        return(None)
    kelvin = 0
    celsius = 0
    fahrenheit = 0
    from_scale = from_scale.strip().upper()
    to_scale = to_scale.strip().upper()

    # return None if the source or destination scales are not within the desinated options
    if from_scale not in {"C", "F", "K"} or to_scale not in {"C", "F", "K"}:
        return None

    if from_scale == "C":
        celsius = temperature
        fahrenheit = (temperature * 9 / 5) + 32
        kelvin = (temperature + 273.15)

    if from_scale == "K":
        kelvin = temperature
        celsius = (temperature - 273.15)
        fahrenheit = ((temperature - 273.15) * 9/5) +32

    if from_scale == "F":
        fahrenheit = temperature
        celsius = (temperature - 32) * 5/9
        kelvin =  ((temperature - 32)  * 5/9) + 273.15 

    if kelvin < 0:
        return(None)
    elif to_scale == "C":
        return(celsius)
    elif to_scale == "F":
        return(fahrenheit)
    else:
        return(kelvin)

if __name__ == '__main__':

    # source_temp = input("Input the source temperature: ")
    # source_scale = input("Input the source scale - Celsius (C), Fahrenheit (F), and Kelvin (K): ")
    # destination_scale = input("Input the destination scale - Celsius (C), Fahrenheit (F), and Kelvin (K): ")
    # destination_temp = temp_converter(source_temp, source_scale, destination_scale)
    # print(f"After converting from {source_scale} to {destination_scale}, the temperature is {destination_temp}.")

    destination_temperature1 = temp_converter(0, 'C', 'F')       # Returns: 32.0
    destination_temperature2 = temp_converter(100, 'C', 'F')     # Returns: 212.0
    destination_temperature3 = temp_converter(32, 'F', 'C')      # Returns: 0.0
    destination_temperature4 = temp_converter(0, 'K', 'C')       # Returns: -273.15
    destination_temperature5 = temp_converter(-500, 'C', 'F')    # Returns: None (below absolute zero)
    destination_temperature6 = temp_converter(25, 'X', 'F')      # Returns: None (invalid scale)

    print(f"Test 1 Expected value is 32. Actual value is {destination_temperature1}.")
    print(f"Test 2 Expected value is 212.0. Actual value is {destination_temperature2}.")
    print(f"Test 3 Expected value is 0. Actual value is {destination_temperature3}.")
    print(f"Test 4 Expected value is -273.15. Actual value is {destination_temperature4}.")
    print(f"Test 5 Expected value is None. Actual value is {destination_temperature5}.")
    print(f"Test 6 Expected value is None. Actual value is {destination_temperature6}.")