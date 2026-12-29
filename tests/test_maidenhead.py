"""Run from the repository root with python -m unittest discover -s tests."""

import unittest

from src.MaidenheadLocator import latLongToLocator, locatorToLatLng


class MaidenheadTests(unittest.TestCase):
    def test_six_character_center(self):
        point = locatorToLatLng("JJ00AA")
        self.assertAlmostEqual(point["lng"], 1 / 24)
        self.assertAlmostEqual(point["lat"], 1 / 48)

    def test_eight_character_center(self):
        point = locatorToLatLng("JJ00AA00")
        self.assertAlmostEqual(point["lng"], 1 / 240)
        self.assertAlmostEqual(point["lat"], 1 / 480)

    def test_ten_character_centers(self):
        # The last letter pair divides its parent cell into 24 x 24 cells.
        for last in ("A", "M", "X"):
            with self.subTest(last=last):
                offset = ord(last) - ord("A") + 0.5
                point = locatorToLatLng("JJ00AA00" + last * 2)
                self.assertAlmostEqual(point["lng"], offset / (120 * 24))
                self.assertAlmostEqual(point["lat"], offset / (240 * 24))

    def test_six_character_round_trip(self):
        for grid in ("AA00AA", "FN31PR", "IO91WM", "QF56OC", "RR99XX"):
            with self.subTest(grid=grid):
                point = locatorToLatLng(grid)
                self.assertEqual(latLongToLocator(point["lat"], point["lng"]), grid)

    def test_case_and_whitespace(self):
        self.assertEqual(locatorToLatLng(" fn31pr\n"), locatorToLatLng("FN31PR"))

    def test_reject_invalid_input(self):
        for grid in ("", "SS00AA", "AA00AY", "AA00AA0", "JJ00AA00ZZ"):
            with self.subTest(grid=grid):
                self.assertIs(locatorToLatLng(grid), False)
