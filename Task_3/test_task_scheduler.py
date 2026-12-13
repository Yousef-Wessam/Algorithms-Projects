import unittest
from main import MaxHeap

class TestMaxHeap(unittest.TestCase):
    def test_priority_order(self):
        h = MaxHeap()
        for name, priority in [("Low", 2), ("High", 9), ("Medium", 5)]:
            h.insert({"name": name, "priority": priority})
        self.assertEqual([h.extract_max()["priority"] for _ in range(3)], [9, 5, 2])

    def test_empty(self):
        self.assertIsNone(MaxHeap().extract_max())

    def test_one_item(self):
        h = MaxHeap()
        h.insert({"name": "Only", "priority": 4})
        self.assertEqual(h.extract_max()["name"], "Only")
        self.assertEqual(h.heap, [])

    def test_insert_after_extract(self):
        h = MaxHeap()
        h.insert({"name": "A", "priority": 3})
        h.extract_max()
        h.insert({"name": "B", "priority": 7})
        self.assertEqual(h.extract_max()["name"], "B")

if __name__ == "__main__":
    unittest.main()
