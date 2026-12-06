import unittest
import core

class TestTool(unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(core.topo_waves({'a':[], 'b':['a'], 'c':['a']}), [['a'], ['b', 'c']])

if __name__ == "__main__":
    unittest.main()
