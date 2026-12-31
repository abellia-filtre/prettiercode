# test_prettiercode.py
"""
Tests for prettiercode module.
"""

import unittest
from prettiercode import prettiercode

class Testprettiercode(unittest.TestCase):
    """Test cases for prettiercode class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = prettiercode()
        self.assertIsInstance(instance, prettiercode)
        
    def test_run_method(self):
        """Test the run method."""
        instance = prettiercode()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
