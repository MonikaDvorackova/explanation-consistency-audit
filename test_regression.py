import unittest
from main import audit
class Regression(unittest.TestCase):
    def test_invalid(self):
        with self.assertRaises(ValueError): audit(1,1,[float('nan')],[1])
        with self.assertRaises(ValueError): audit(1,1,[1],[1],float('inf'))
    def test_valid(self):
        self.assertEqual(audit(1,1,[1],[1])['attribution_cosine'],1)
