#!/usr/bin/env python3
"""
GUI Launcher for File Organizer.
Simple launcher script to start the GUI application.
"""

import sys
import os
from pathlib import Path

# Add current directory to path so we can import our modules
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

try:
    from gui import main
    
    if __name__ == "__main__":
        print("Starting File Organizer GUI...")
        main()
        
except ImportError as e:
    print(f"Error importing modules: {e}")
    print("Please ensure all required files are in the same directory:")
    print("- gui.py")
    print("- main.py") 
    print("- config.py")
    print("- logger.py")
    print("- file_scanner.py")
    print("- file_categorizer.py")
    print("- folder_manager.py")
    print("- file_mover.py")
    print("- utils.py")
    sys.exit(1)
    
except Exception as e:
    print(f"Error starting GUI: {e}")
    sys.exit(1)