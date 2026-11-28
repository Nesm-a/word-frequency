import unittest
from wf import top

class T(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(top("Cat cat dog. The cat!", 2), [("cat", 3), ("dog", 1)])
    def test_keep_stop(self):
        self.assertEqual(top("the the a", 1, skip_stop=False), [("the", 2)])
if __name__ == "__main__": unittest.main()
