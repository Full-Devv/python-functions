"""
File scanning functionality for the file organizer.
"""

import os
from pathlib import Path
from typing import List, Tuple
from config import IGNORE_FILES, MIN_FILE_SIZE


def scan_directory(directory_path: str, recursive: bool = False) -> List[Path]:
    """
    Scan a directory for files to organize.
    
    Args:
        directory_path (str): Path to the directory to scan
        recursive (bool): Whether to scan subdirectories recursively
        
    Returns:
        List[Path]: List of file paths found in the directory
        
    Raises:
        ValueError: If directory doesn't exist or isn't accessible
    """
    directory = Path(directory_path)
    
    if not directory.exists():
        raise ValueError(f"Directory does not exist: {directory_path}")
    
    if not directory.is_dir():
        raise ValueError(f"Path is not a directory: {directory_path}")
    
    files = []
    
    try:
        if recursive:
            # Use rglob for recursive scanning
            pattern = "**/*"
            for item in directory.rglob(pattern):
                if _is_valid_file(item):
                    files.append(item)
        else:
            # Scan only the immediate directory
            for item in directory.iterdir():
                if _is_valid_file(item):
                    files.append(item)
                    
    except PermissionError as e:
        raise ValueError(f"Permission denied accessing directory: {directory_path}")
    
    return sorted(files)


def get_file_info(file_path: Path) -> Tuple[str, int, str]:
    """
    Get information about a file.
    
    Args:
        file_path (Path): Path to the file
        
    Returns:
        Tuple[str, int, str]: File extension, size in bytes, and modification date
    """
    try:
        stats = file_path.stat()
        extension = file_path.suffix.lower()
        size = stats.st_size
        
        # Format modification time as YYYY-MM-DD
        from datetime import datetime
        mod_time = datetime.fromtimestamp(stats.st_mtime)
        mod_date = mod_time.strftime("%Y-%m-%d")
        
        return extension, size, mod_date
        
    except (OSError, PermissionError):
        return "", 0, ""


def filter_files_by_size(files: List[Path], min_size: int = MIN_FILE_SIZE) -> List[Path]:
    """
    Filter files by minimum size.
    
    Args:
        files (List[Path]): List of file paths
        min_size (int): Minimum file size in bytes
        
    Returns:
        List[Path]: Filtered list of files
    """
    filtered_files = []
    
    for file_path in files:
        try:
            if file_path.stat().st_size >= min_size:
                filtered_files.append(file_path)
        except (OSError, PermissionError):
            # Skip files we can't access
            continue
    
    return filtered_files


def _is_valid_file(path: Path) -> bool:
    """
    Check if a path represents a valid file to process.
    
    Args:
        path (Path): Path to check
        
    Returns:
        bool: True if the file should be processed
    """
    # Must be a file (not directory)
    if not path.is_file():
        return False
    
    # Skip hidden files (starting with .)
    if path.name.startswith('.'):
        return False
    
    # Skip files in the ignore list
    if path.name in IGNORE_FILES:
        return False
    
    # Skip files that are too small
    try:
        if path.stat().st_size < MIN_FILE_SIZE:
            return False
    except (OSError, PermissionError):
        return False
    
    return True


def count_files_by_extension(files: List[Path]) -> dict:
    """
    Count files grouped by their extensions.
    
    Args:
        files (List[Path]): List of file paths
        
    Returns:
        dict: Dictionary with extensions as keys and counts as values
    """
    extension_counts = {}
    
    for file_path in files:
        extension = file_path.suffix.lower()
        if not extension:
            extension = "no_extension"
        
        extension_counts[extension] = extension_counts.get(extension, 0) + 1
    
    return extension_counts