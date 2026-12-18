from unittest import TestCase
from conversation import initialize, clear


class Sessions(TestCase):
    def test_separation(self):
        a, b = {}, {}
        initialize(a)
        a["messages"].append({"content": "A"})
        initialize(b)
        self.assertEqual(len(b["messages"]), 1)
        b["messages"].append({"content": "B"})
        clear(a)
        initialize(a)
        self.assertEqual(a["messages"], [])
        self.assertEqual(b["messages"][-1]["content"], "B")
