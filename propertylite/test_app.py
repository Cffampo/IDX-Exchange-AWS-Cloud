import unittest
from decimal import Decimal
from unittest.mock import patch

import app


class PropertyLiteTests(unittest.TestCase):

    def setUp(self):
        self.client = app.app.test_client()

    def test_health(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "ok")
        self.assertEqual(response.json["version"], "2.0")

    @patch("app.table.scan")
    def test_list_properties(self, mock_scan):
        mock_scan.return_value = {
            "Items": [
                {
                    "L_ListingID": "R100234",
                    "L_City": "Sacramento",
                    "L_SystemPrice": Decimal("450000")
                }
            ]
        }

        response = self.client.get("/properties")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json), 1)
        self.assertEqual(response.json[0]["L_SystemPrice"], 450000)

    @patch("app.table.scan")
    def test_filter_properties_by_city(self, mock_scan):
        mock_scan.return_value = {
            "Items": [
                {
                    "L_ListingID": "R100234",
                    "L_City": "Sacramento"
                }
            ]
        }

        response = self.client.get("/properties?city=Sacramento")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json[0]["L_City"], "Sacramento")
        self.assertIn("FilterExpression", mock_scan.call_args.kwargs)

    @patch("app.table.get_item")
    def test_get_existing_property(self, mock_get_item):
        mock_get_item.return_value = {
            "Item": {
                "L_ListingID": "R100234",
                "L_City": "Sacramento",
                "L_SystemPrice": Decimal("450000")
            }
        }

        response = self.client.get("/properties/R100234")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["L_ListingID"], "R100234")
        self.assertEqual(response.json["L_SystemPrice"], 450000)

    @patch("app.table.get_item")
    def test_get_missing_property(self, mock_get_item):
        mock_get_item.return_value = {}

        response = self.client.get("/properties/INVALID")

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json["error"], "not found")


if __name__ == "__main__":
    unittest.main()
