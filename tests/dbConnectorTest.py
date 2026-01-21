import unittest
from core import db_connector

class TestDatabase(unittest.TestCase):
    def test_connection(self):
        try:
            conn = db_connector.connect_database()
            self.assertIsNotNone(conn)
        except Exception as e:
            self.fail(f"Verbindung fehlgeschlagen: {e}")

