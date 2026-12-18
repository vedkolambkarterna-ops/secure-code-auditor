import unittest
from analyze import analyze
class Tests(unittest.TestCase):
    def test_nested_calls_in_source_order(self):
        source = "def example():\n    eval(data)\nexec(data)"
        results = analyze([{"file": "demo.py", "source": source}])
        self.assertEqual([item["line"] for item in results], [2, 3])

    def test_eval(self):
        self.assertEqual(len(analyze([dict(file="x",source="eval(x)")])),1)
    def test_safe(self):
        self.assertEqual(analyze([dict(file="x",source="sum([1, 2])")]),[])
    def test_invalid(self):
        self.assertEqual(analyze([dict(file="x",source="(")])[0]["rule"],"parse_error")
