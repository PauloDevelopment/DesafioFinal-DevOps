import unittest
from app import app
import werkzeug

# Patch temporário para adicionar o atributo '__version__' em werkzeug 
if not hasattr(werkzeug, '__version__'): 
    werkzeug.__version__ = "mock-version"

class APITestCase(unittest.TestCase): 
    @classmethod 
    def setUpClass(cls): 
        # Criação do cliente de teste 
        cls.client = app.test_client()
    
    def test_home_content_type(self):
        response = self.client.get('/')
        self.assertEqual(response.content_type, "application/json")

    def test_items_len(self):
        response = self.client.get('/items')
        self.assertEqual(len(response.json["items"]), 3)

    def test_login_is_post_only(self):
        response = self.client.get('/login')
        self.assertEqual(response.status_code, 405)

if __name__ == '__main__':
    unittest.main()