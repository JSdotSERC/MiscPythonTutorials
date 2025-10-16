#exceptiontests.py
#python exception testing

#function for testing list indices
def getlistval(value):
    nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    return nums[value] #returns item at index (value)
    #this MAY raise an IndexError!
    
#function for validating a value
def validatevalue(value):
    if value < 0:
        raise ValueError("Values cannot be negative.")
    else:
        return value
    
def general_exception_test(value):
    try:
        return int(value)
    except ValueError:
        print('Invalid value.')
    except Exception:
        print('Something else went wrong!')