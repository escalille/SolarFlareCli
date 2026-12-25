# test_solarflarecli.py
"""
Tests for SolarFlareCli module.
"""

import unittest
from solarflarecli import SolarFlareCli

class TestSolarFlareCli(unittest.TestCase):
    """Test cases for SolarFlareCli class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = SolarFlareCli()
        self.assertIsInstance(instance, SolarFlareCli)
        
    def test_run_method(self):
        """Test the run method."""
        instance = SolarFlareCli()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
