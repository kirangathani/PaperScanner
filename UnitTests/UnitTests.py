"""Note that when the project grows, and there are enough UnitTest classes to stratify, we will move to 
Having multiple subdirectories within the UnitTests directory, adding an extra layer of organisation..."""

import unittest
from SystemTools import SystemTools

class TestConfigFunctions(unittest.TestCase):
    
    @unittest.patch("os.path.isfile")
    def test_check_file_exists(self, mock_isfile):
        # Test case where file exists
        mock_isfile.return_value = True
        SystemTools.check_file_exists("dummy_path")  # Will fail if FileNotFoundError is raised
        
        # Test case where file does not exist
        mock_isfile.return_value = False
        with self.assertRaises(FileNotFoundError):
            SystemTools.check_file_exists("dummy_path")