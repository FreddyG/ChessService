import unittest
from fastapi.testclient import TestClient
from main import app

class MyTestCase(unittest.TestCase):
    def test_something(self):
        client = TestClient(app)

        response = client.get("/")
        assert response.status_code == 200
        self.assertEqual(response.json(), {"message": "Hello World"})


if __name__ == '__main__':
    unittest.main()








