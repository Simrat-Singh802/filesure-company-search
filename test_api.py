
import unittest
from app import app


class FileSureAPITests(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    # Test homepage
    def test_homepage(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"FileSure", response.data)

    # Test filter options API
    def test_options_api(self):
        response = self.client.get("/options")

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertIn("states", data)
        self.assertIn("statuses", data)

        self.assertTrue(data["states"])
        self.assertTrue(data["statuses"])

    # Test valid company search
    def test_valid_search(self):
        response = self.client.get(
            "/search?q=Kaveriya%20Trading"
        )

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertIn("results", data)
        self.assertIn("message", data)
        self.assertTrue(data["results"])

    # Test empty query
    def test_empty_search(self):
        response = self.client.get("/search?q=")

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(data["results"], [])
        self.assertIn("Please enter", data["message"])

    # Test special characters
    def test_invalid_characters(self):
        response = self.client.get("/search?q=%40%40%40%23%23%23")

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(data["results"], [])
        self.assertIn("valid letters or numbers", data["message"])

    # Test very long query
    def test_long_query(self):
        query = "A" * 151

        response = self.client.get(
            "/search",
            query_string={"q": query}
        )

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(data["results"], [])
        self.assertIn("150 characters", data["message"])

    # Test unknown company
    def test_unknown_company(self):
        response = self.client.get(
            "/search?q=XYZ%20Unknown%20Company"
        )

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(data["results"], [])
        self.assertIn("No matching companies", data["message"])

    # Test unknown route
    def test_unknown_route(self):
        response = self.client.get("/unknown-route")

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main(verbosity=2)
