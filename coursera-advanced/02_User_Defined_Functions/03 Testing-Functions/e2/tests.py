"""
A test script to test the module funcs.py

Author: GHARCHITECHT
Date: 26TH JUNE 2022
"""
import introcs      # For assert_equals and assert_true
import funcs        # This is what we are testing


# Script Code
def test_has_a_vowel():
    """
    Test procedure for has_a_vowel
    """
    print('Testing has_a_vowel')

    result = funcs.has_a_vowel("aeiou")
    introcs.assert_equals(True, result)

    result = funcs.has_a_vowel("i")
    introcs.assert_equals(True, result)

    result = funcs.has_a_vowel("o")
    introcs.assert_equals(True, result)

    result = funcs.has_a_vowel("breed")
    introcs.assert_equals(True, result)

    result = funcs.has_a_vowel("u")
    introcs.assert_equals(True, result)

    result = funcs.has_a_vowel("skittles")
    introcs.assert_equals(True, result)

    result = funcs.has_a_vowel("sky")
    introcs.assert_equals(False, result)

    result = funcs.has_a_vowel("tsktsk")
    introcs.assert_equals(False, result)

    result = funcs.has_a_vowel("umbrella")
    introcs.assert_equals(True, result)

    result = funcs.has_a_vowel("monkeypox")
    introcs.assert_equals(True, result)
    
    

def test_has_y_vowel():
    """
    Test procedure for has_y_vowel
    """
    print('Testing has_y_vowel')

    result = funcs.has_y_vowel("sky")
    introcs.assert_equals(True, result)

    result = funcs.has_y_vowel("tye")
    introcs.assert_equals(True, result)

    result = funcs.has_y_vowel("yyyyyy")
    introcs.assert_equals(True, result)

    result = funcs.has_y_vowel("ecornell")
    introcs.assert_equals(False, result)

    result = funcs.has_y_vowel("yacht")
    introcs.assert_equals(False, result)

    result = funcs.has_y_vowel("abysm")
    introcs.assert_equals(True, result)

    result = funcs.has_y_vowel("zayin")
    introcs.assert_equals(True, result)

    result = funcs.has_y_vowel("array")
    introcs.assert_equals(True, result)

    result = funcs.has_y_vowel("buy")
    introcs.assert_equals(True, result)

    result = funcs.has_y_vowel("monkeypox")
    introcs.assert_equals(True, result)

    

test_has_a_vowel()
test_has_y_vowel()

print('Module funcs is working correctly')
