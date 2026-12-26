# test_phppannacotta.py
"""
Tests for PhpPannaCotta module.
"""

import unittest
from phppannacotta import PhpPannaCotta

class TestPhpPannaCotta(unittest.TestCase):
    """Test cases for PhpPannaCotta class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = PhpPannaCotta()
        self.assertIsInstance(instance, PhpPannaCotta)
        
    def test_run_method(self):
        """Test the run method."""
        instance = PhpPannaCotta()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
