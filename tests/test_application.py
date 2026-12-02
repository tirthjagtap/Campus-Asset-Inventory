
# Automated tests for Campus Asset Inventory System

import unittest
import json
import tempfile
from pathlib import Path
from unittest.mock import patch

from services.asset_service import (
    add_asset,
    update_asset,
    delete_asset,
    issue_asset,
    return_asset
)

from services.validation import (
    validate_asset,
    validate_transaction
)


class TestAssetManagement(unittest.TestCase):

    # Create a temporary JSON file for testing
    def setUp(self):

        self.temp_folder = tempfile.TemporaryDirectory()
        self.test_file = Path(self.temp_folder.name) / "assets.json"

        # Use the temporary file instead of the actual project data
        self.file_patch = patch(
            "storage.json_storage.DATA_FILE",
            self.test_file
        )
        self.file_patch.start()

        # Start with an empty asset list
        with open(self.test_file, "w") as file:
            json.dump([], file)

    # Read records from the test JSON file
    def read_records(self):

        with open(self.test_file, "r") as file:
            return json.load(file)

    # Stop the temporary file setup
    def tearDown(self):

        self.file_patch.stop()
        self.temp_folder.cleanup()

    # Test adding an asset
    def test_add_asset(self):

        add_asset(
            "LAP001",
            "HP Laptop",
            "Laptop",
            "15-06-2025",
            "Good"
        )

        records = self.read_records()

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["asset_id"], "LAP001")

    # Test preventing duplicate asset IDs
    def test_duplicate_asset(self):

        add_asset(
            "LAP001",
            "HP Laptop",
            "Laptop",
            "15-06-2025",
            "Good"
        )

        add_asset(
            "LAP001",
            "Dell Laptop",
            "Laptop",
            "20-06-2025",
            "Excellent"
        )

        records = self.read_records()

        self.assertEqual(len(records), 1)

    # Test updating an asset
    def test_update_asset(self):

        add_asset(
            "LAP001",
            "HP Laptop",
            "Laptop",
            "15-06-2025",
            "Good"
        )

        update_asset(
            "LAP001",
            "HP Laptop Pro",
            "Laptop",
            "15-06-2025",
            "Excellent"
        )

        records = self.read_records()

        self.assertEqual(records[0]["name"], "HP Laptop Pro")
        self.assertEqual(records[0]["condition"], "Excellent")

    # Test issuing and returning an asset
    def test_issue_and_return_asset(self):

        add_asset(
            "LAP001",
            "HP Laptop",
            "Laptop",
            "15-06-2025",
            "Good"
        )

        issue_asset(
            "LAP001",
            "Rahul Sharma",
            "27-11-2026",
            "30-11-2026"
        )

        records = self.read_records()

        self.assertEqual(records[0]["status"], "Issued")
        self.assertEqual(records[0]["borrower_name"], "Rahul Sharma")

        return_asset("LAP001")

        records = self.read_records()

        self.assertEqual(records[0]["status"], "Available")
        self.assertNotIn("borrower_name", records[0])

    # Test preventing deletion of an issued asset
    def test_delete_issued_asset(self):

        add_asset(
            "LAP001",
            "HP Laptop",
            "Laptop",
            "15-06-2025",
            "Good"
        )

        issue_asset(
            "LAP001",
            "Rahul Sharma",
            "27-11-2026",
            "30-11-2026"
        )

        delete_asset("LAP001")

        records = self.read_records()

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["status"], "Issued")

    # Test input validation
    def test_input_validation(self):

        self.assertTrue(
            validate_asset(
                "LAP001",
                "HP Laptop",
                "Laptop",
                "15-06-2025",
                "Good"
            )
        )

        self.assertFalse(
            validate_asset(
                "LAP002",
                "",
                "Laptop",
                "15-06-2025",
                "Good"
            )
        )

        self.assertFalse(
            validate_transaction(
                "30-11-2026",
                "27-11-2026"
            )
        )


# Run all tests
if __name__ == "__main__":
    unittest.main()
