import unittest
from utils import log_message

class TestUtils(unittest.TestCase):
    def test_log_message(self):
        """Test logging a message"""
        log_message("Hello, world!")
        # Assert that the message was logged

if __name__ == "__main__":
    unittest.main()