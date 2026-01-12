# Task 2: Using the Math Module for Calculations
 
# Problem Statement: Write a Python program that:
# 1.   Asks the user for a number as input.
# 2.   Uses the math module to calculate the:
# o   Square root of the number
# o   Natural logarithm (log base e) of the number
# o   Sine of the number (in radians)
# 3.   Displays the calculated results.
#  Expected Output:
#  For example, if the user enters 25, the output should be:

import math

n = float(input("Enter a number: "))

n_square_root = math.sqrt(n)
n_log =math.log(n)
n_sin=math.sin(n)


print(f"Square root: {n_square_root}")
print(f"Logarithm: {n_log}")
print(f"n_sin: {n_sin}")
