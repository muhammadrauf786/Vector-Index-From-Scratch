import unittest
import sys
import os
import numpy as np

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))
from vector_index import VectorIndex

class TestVectorIndex(unittest.TestCase):
    def test_search(self):
        index = VectorIndex()
        index.add([1, 0, 0], "A")
        index.add([0, 1, 0], "B")
        
        results = index.search([1, 0, 0], k=1)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0][1], "A")

if __name__ == '__main__':
    unittest.main()
