import csv
import os
import tempfile
import unittest
from unittest.mock import patch

import asset_tracking_system as tracker


class AssetTrackingTests(unittest.TestCase):
    def setUp(self):
        self.asset = {
            "Asset Tag": "A0001",
            "Room Tag": "R101",
            "Asset State": "In Storage",
            "In Use": "No",
            "Date Last Imaged": "01/01/2026",
            "Notes": "Spare laptop",
        }

    def test_find_asset_by_tag(self):
        self.assertIs(tracker.find_asset_by_tag([self.asset], "A0001"), self.asset)
        self.assertIsNone(tracker.find_asset_by_tag([self.asset], "Z9999"))

    def test_asset_state_validation(self):
        self.assertTrue(tracker.is_valid_asset_state("Needs Repair"))
        self.assertFalse(tracker.is_valid_asset_state("In Use"))

    def test_write_assets_to_csv(self):
        with tempfile.TemporaryFile(mode="w+", newline="") as file:
            tracker.write_assets_to_csv(file, [self.asset])
            file.seek(0)
            rows = list(csv.reader(file))

        self.assertEqual(rows[0][0], "Asset Tag")
        self.assertEqual(rows[1][0], "A0001")

    def test_load_skips_duplicate_and_invalid_rows(self):
        rows = [
            ["Asset Tag", "Room Tag", "Asset State", "In Use", "Date Last Imaged", "Notes"],
            ["A0001", "R101", "In Storage", "No", "01/01/2026", "Valid"],
            ["A0001", "R101", "In Storage", "No", "01/01/2026", "Duplicate"],
            ["BAD", "R101", "In Storage", "No", "01/01/2026", "Invalid"],
        ]

        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "assets.csv")
            with open(path, "w", newline="") as file:
                csv.writer(file).writerows(rows)

            previous = os.getcwd()
            os.chdir(directory)
            try:
                assets = []
                with patch("builtins.input", return_value="assets"):
                    loaded = tracker.load_assets_from_file(assets, tracker.rooms)
            finally:
                os.chdir(previous)

        self.assertTrue(loaded)
        self.assertEqual(len(assets), 1)


if __name__ == "__main__":
    unittest.main()
