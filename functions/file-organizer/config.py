"""
Configuration file for the file organizer.
Modify these settings to customize the behavior.
"""

import os
from pathlib import Path

# Default directory to organize (user's Downloads folder)
DEFAULT_TARGET_DIR = str(Path.home() / "Downloads")

# File categories and their extensions
FILE_CATEGORIES = {
    "Documents": [
        ".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", 
        ".pages", ".tex", ".wpd", ".md", ".epub"
    ],
    "Images": [
        ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", 
        ".svg", ".webp", ".ico", ".raw", ".psd", ".ai"
    ],
    "Videos": [
        ".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", 
        ".webm", ".m4v", ".3gp", ".ogv", ".mpg", ".mpeg"
    ],
    "Audio": [
        ".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma", 
        ".m4a", ".opus", ".aiff", ".au", ".ra"
    ],
    "Archives": [
        ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", 
        ".xz", ".z", ".lz", ".lzma", ".cab", ".iso"
    ],
    "Code": [
        ".py", ".js", ".html", ".css", ".java", ".cpp", 
        ".c", ".php", ".rb", ".go", ".rs", ".swift", 
        ".kt", ".ts", ".jsx", ".vue", ".json", ".xml", 
        ".yaml", ".yml", ".sql", ".sh", ".bat"
    ],
    "Spreadsheets": [
        ".xlsx", ".xls", ".csv", ".ods", ".numbers", 
        ".tsv", ".xlsm", ".xlsb"
    ],
    "Presentations": [
        ".pptx", ".ppt", ".odp", ".key", ".pps", ".ppsx"
    ],
    "Executables": [
        ".exe", ".msi", ".deb", ".rpm", ".dmg", ".pkg", 
        ".app", ".appimage", ".snap", ".flatpak"
    ]
}

# Folder for uncategorized files
MISC_FOLDER = "Miscellaneous"

# Files to ignore (system files, hidden files, etc.)
IGNORE_FILES = {
    ".DS_Store", "Thumbs.db", "desktop.ini", 
    ".gitignore", ".gitkeep", "__pycache__"
}

# Minimum file size to process (in bytes) - avoids tiny system files
MIN_FILE_SIZE = 1  # 1 byte

# Whether to create date-based subfolders (YYYY-MM format)
USE_DATE_SUBFOLDERS = False

# Dry run mode - set to True to see what would happen without actually moving files
DRY_RUN = False

# Logging configuration
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR
LOG_TO_FILE = True
LOG_FILE_NAME = "file_organizer.log"