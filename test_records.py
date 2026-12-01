import unittest
from read_input import read_input


class RecordsTest(unittest.TestCase):
    def test_scene_inputs(self):
        '反向建议与实向不同，且当窗有风影更正。'
        _, r = read_input()
        self.assertEqual(r['events'][4]['direction'],r['events'][6]['direction'])
        self.assertNotEqual(r['events'][4]['direction'],r['events'][5]['direction'])
        self.assertLess(r['events'][8]['tick'],r['events'][7]['tick'])
