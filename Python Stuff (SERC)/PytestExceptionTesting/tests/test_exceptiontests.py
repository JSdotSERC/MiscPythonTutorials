import exceptiontests as et 
import pytest as pt 

def test_getlistval():
    index = 10
    with pt.raises(IndexError):
        et.getlistval(index)
        
def test_validatevalue():
    value = -4
    with pt.raises(ValueError):
        et.validatevalue(value)
        
def test_validatevalue_message():
    value = -4
    with pt.raises(ValueError) as ex:
        et.validatevalue(value)
    assert str(ex.value) == "Values cannot be negative."