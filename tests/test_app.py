import unittest
from unittest.mock import Mock, patch

import requests

import app


class TestApp(unittest.TestCase):
    def test_validation(self):
        self.assertEqual(app.validate_location(" Dumai "), "Dumai")
        with self.assertRaises(ValueError):
            app.validate_location("123")

    def test_formats(self):
        self.assertEqual(app.format_distance(1609.34, "imperial"), "1.00 mi")
        self.assertEqual(app.format_distance(1500, "metric"), "1.50 km")
        self.assertEqual(app.format_duration(3661000), "01:01:01")

    @patch("app.geocode", return_value="0.5,101.4")
    @patch("app.fetch_json")
    def test_route_success(self, fetch, geo):
        fetch.return_value = {"paths": [{"distance": 1}]}
        self.assertEqual(app.get_route("A", "B", "car", "key"), {"distance": 1})

    @patch("app.fetch_json", return_value={"hits": []})
    def test_location_not_found(self, fetch):
        with self.assertRaises(RuntimeError):
            app.geocode("Nowhere", "key")

    @patch("app.requests.get")
    def test_wrong_key(self, get):
        get.return_value = Mock(status_code=401, json=lambda: {"message": "Wrong credentials"})
        with self.assertRaisesRegex(RuntimeError, "401"):
            app.fetch_json("http://x", {})

    @patch("app.requests.get", side_effect=requests.ConnectionError)
    def test_connection_error(self, get):
        with self.assertRaises(RuntimeError):
            app.fetch_json("http://x", {})


if __name__ == "__main__":
    unittest.main()
