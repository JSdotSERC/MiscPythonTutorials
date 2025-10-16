#test file for testing exceptions
import exceptiontests as et
import unittest as ut 

class tests_exceptiontests(ut.TestCase):
    def test_getlistval(self):
        index = 10
        with self.assertRaises(IndexError):
            et.getlistval(index)
            
    def test_validatevalue(self):
        value = -5
        with self.assertRaises(ValueError):
            et.validatevalue(value)
            
    def test_validatevalue_message(self):
        value = -5
        with self.assertRaises(ValueError) as ve:
            et.validatevalue(value)
        self.assertEqual(str(ve.exception), "Values cannot be negative.")
        
    def test_general_exception(self):
        value = 'u'
        with self.assertRaises(ValueError):
            et.general_exception_test(value)
        
if __name__ == "__main__":
    ut.main()