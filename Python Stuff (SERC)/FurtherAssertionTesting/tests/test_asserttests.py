#test_asserttests.py

#pytest assert tests file

import asserttests as at 
import pytest as pt 

#function for checking if a float is in range
def inrange(value, target, r):
    ubound = target + r
    lbound = target - r
    return value >= lbound and value <= ubound

def test_concat():
    exp = 'onetwo'
    act = at.concat('one', 'two')
    assert exp == act
    
def test_multiply():
    exp = 35
    act = at.multiply(5,7)
    assert exp == act 
    
def test_gethalf(): #testing that result is within a range
     exp = 4.5
     act = at.gethalf(9.0)
     r = 0.1
     assert inrange(act, exp, r) == True
     
def test_gethalf_approx():
    exp = 4.5
    act = at.gethalf(9.0)
    assert act == pt.approx(exp, abs = 0.1)
     