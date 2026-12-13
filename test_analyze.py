import unittest
from analyze import analyze
class Tests(unittest.TestCase):
    def test_eval(self):
        self.assertEqual(len(analyze([dict(file="x",source="eval(x)")])),1)
    def test_safe(self):
        self.assertEqual(analyze([dict(file="x",source="sum([1, 2])")]),[])
    def test_invalid(self):
        self.assertEqual(analyze([dict(file="x",source="(")])[0]["rule"],"parse_error")
