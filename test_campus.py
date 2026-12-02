import unittest
from campus import check, BOOKINGS

class CampusTests(unittest.TestCase):
    def test_zero(self): self.assertFalse(check(100, 0)[0])
    def test_max(self): self.assertTrue(check(100, 120)[0])
    def test_over_max(self): self.assertFalse(check(100, 121)[0])
    def test_overlap(self): self.assertFalse(check(70, 10)[0])
    def test_blocked(self): self.assertFalse(check(100, 10, blocked=True)[0])
    def test_adjacent(self):
        self.assertTrue(check(30, 30)[0])
        self.assertTrue(check(90, 10)[0])
    def test_unchanged(self):
        before = tuple(BOOKINGS)
        check(70, 10); check(100, 121); check(100, 120)
        self.assertEqual(BOOKINGS, before)
    def test_past(self): self.assertFalse(check(0, 10)[0])
    def test_invalid_type(self): self.assertFalse(check(100, '121')[0])
    def test_121_feedback(self):
        self.assertEqual(check(100, 121), (False, 'Duration cannot exceed 120 minutes. Enter 1 to 120 minutes.'))
