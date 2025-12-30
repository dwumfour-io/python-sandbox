"""
A module with an incomplete function.

This function was implemented using the backwards-design technique.

Author: Joseph Dwumfour
Date: 2nd June 2022
"""
import introcs


def second_in_list(s):
    """
    Returns: the second item in comma-separated list
    
    The final result should not have any whitespace around the edges.
    
    Example: second_in_list('apple, banana, orange') returns 'banana'
    Example: second_in_list('  do  ,  re  ,  me  ,  fa  ') returns 're'
    Example: second_in_list('z,y,x,w') returns 'y'
    
    Parameter s: The list of items
    Precondition: s is a string of at least three items separated by commas.
    """
    #import introcs
    # s =  ('apple, banana, orange')

    #pos1=introcs.index_str(s,',',5)
    #pos2=introcs.index_str(s,',',13)

    comma1 = introcs.find_str(s,',')
    comma2 = introcs.find_str(s,',',comma1+1)
    
    slice = s[comma1+1:comma2]
    result = introcs.strip(slice)
    
    return result