"""  
A module to demonstrate global variables.

Author: JOSEPH DWUMFOUR
Date: 20TH JUNE 2022
"""

# The global variable
VAR = 1

def next():
    """
    Returns and increments the value of VAR.
    """
    global VAR 
    
    result = VAR
    VAR = VAR + 1

    return result 





