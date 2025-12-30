"""
A test script to test the module funcs.py

Author: JDWUMFOUR
Date: 25TH June 2022
"""
import introcs      # For assert_equals
import funcs        # This is what we are testing


# Put your code below this line
result = funcs.has_a_vowel("aieou")
introcs.assert_equals(True, result)

# Do not write below this line
print('Module funcs is working correctly')
