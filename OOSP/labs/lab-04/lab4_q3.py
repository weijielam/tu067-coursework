# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 4
# - Question: 3
#
# Create a definition called “temperature_converter” that has two keyword and default (to none)
# arguments. This definition should allow the user to enter as an argument EITHER Celsius or Fahrenheit
# (you may assume that the program body will only enter one argument). This must then RETURN the
# temperature converted to the alternative scale.
# Fahrenheit to Celsius = (Fahrenheit – 32) * 0.5666
# Celsius to Fahrenheit = (Celsius * 1.8) + 32
# Test this definition with the following arguments and print the returned value:
# • celsius=50
# • Fahrenheit=102

def temperature_converter(celsius=None, fahrenheit=None):
    if celsius is not None:
        return (celsius * 1.8) + 32
    elif fahrenheit is not None:
        return (fahrenheit - 32) * 0.5666
    else:
        return None
    
if __name__ == "__main__":
    print(temperature_converter(celsius=50))
    print(temperature_converter(fahrenheit=212))
    print(temperature_converter())