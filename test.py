import unittest

from lab4 import mes

class Test(unittest.TestCase):
    def test_mes(self):
        res=mes()
        self.assertEqual(res,"Hello world")

if __name__=="__main__":
    unittest.main()