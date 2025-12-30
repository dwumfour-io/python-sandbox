"""
A test script to test the module funcs.py

Author: GHArchitecht
Date: 25TH June 2022
"""
import introcs      # For assert_equals
import funcs        # This is what we are testing


# Put your code below this line
result = funcs.has_a_vowel("aeiou")
introcs.assert_equals(True, result)

result = funcs.has_a_vowel("e")
introcs.assert_equals(True, result)

result = funcs.has_a_vowel("i")
introcs.assert_equals(True, result)

result = funcs.has_a_vowel("o")
introcs.assert_equals(True, result)

result = funcs.has_a_vowel("u")
introcs.assert_equals(True, result)

result = funcs.has_a_vowel("breed")
introcs.assert_equals(True, result)

result = funcs.has_a_vowel("skittles")
introcs.assert_equals(True, result)

result = funcs.has_a_vowel("sky")
introcs.assert_equals(False, result)

result = funcs.has_a_vowel("tsktsk")
introcs.assert_equals(False, result)

result = funcs.has_a_vowel("umbrella")
introcs.assert_equals(True, result)
# Do not write below this line
print('Module funcs is working correctly')
