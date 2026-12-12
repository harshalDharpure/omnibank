import unittest
from demo import run

class DemoTests(unittest.TestCase):
    def test_scenarios(self):
        self.assertFalse(run('hours')['handoff_requested'])
        self.assertTrue(run('handoff')['handoff_requested'])
        self.assertIn('section', run('hours')['source'])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            run("unknown")

if __name__ == "__main__": unittest.main()
