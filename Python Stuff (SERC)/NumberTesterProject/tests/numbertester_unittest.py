#numbertester_unittest.py

import numbertester as nt 
import unittest

class test_numbertester(unittest.TestCase):
    #variables for testing odd and even
    odd = 3
    even = 2
    #define our tests
    def test_odd(self):
        self.assertTrue(nt.isOdd(self.odd)) #should PASS
        
    def test_even(self):
        self.assertFalse(nt.isOdd(self.even)) #should PASS
        
if __name__ == "__main__":
    unittest.main()