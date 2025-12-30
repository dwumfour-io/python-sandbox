""" 
A simple die roller

Author: TheArchitecht
Date: June 14th 2022
"""
# Import the random module
import random
first = input("Type the first number: ")
first = int(first)
last = input("Type the last number: ")
last = int(last)
roll = random.randint(first,last)


print("Choosing a number between " + str(first) + " and " + str(last)+ ".")
print("The number is " + str(roll)+".")