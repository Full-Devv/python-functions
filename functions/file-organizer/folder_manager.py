"""
Folder management functionality for the file organizer.
"""

import os
from pathlib import Path
from datetime import datetime
from typing import List, Optional, Set
from config import USE_DATE_SUBFOLDERS, DRY_RUN


def create_category_folder(base_directory: str, category: str, 
                          file_date: Optional[str] = None) -> Path:
    """
    Create a folder for a specific file category.
    
    Args:
        base_directory (str): Base directory where folders will be created
        category (str): Name of the category
        file_date (str, optional): Date string (YYYY-MM-DD) for date-based subfolders
        
    Returns:
        Path: Path to the created (or existing) folder
        
    Raises:
        OSError: If folder creation fails
    """
    base_path = Path(base_directory)
    
    # Create main category folder path
    category_folder = base_path / category
    
    # Add date subfolder if enabled and date is provided
    if USE_DATE_SUBFOLDERS and file_date:
        try:
            # Convert YYYY-MM-DD to YYYY-MM format
            date_obj = datetime.strptime(file_date, "%Y-%m-%d")
            date_folder = date_obj.strftime("%Y-%m")
            category_folder = category_folder / date_folder
        except ValueError:
            # If date parsing fails, use category folder without date
            pass
    
    # Create the folder if it doesn't exist and not in dry run mode
    if not DRY_RUN:
        try:
            category_folder.mkdir(parents=True, exist_ok=True)
        except OSError as e:
            raise OSError(f"Failed to create folder {category_folder}: {e}")
    
    return category_folder


def create_folders_for_categories(base_directory: str, 
                                 categories: List[str]) -> List[Path]:
    """
    Create folders for multiple categories.
    
    Args:
        base_directory (str): Base directory where folders will be created
        categories (List[str]): List of category names
        
    Returns:
        List[Path]: List of created folder paths
    """
    created_folders = []
    
    for category in categories:
        try:
            folder_path = create_category_folder(base_directory, category)
            created_folders.append(folder_path)
        except OSError as e:
            print(f"Warning: Could not create folder for category '{category}': {e}")
            continue
    
    return created_folders


def ensure_folder_exists(folder_path: Path) -> bool:
    """
    Ensure a folder exists, creating it if necessary.
    
    Args:
        folder_path (Path): Path to the folder
        
    Returns:
        bool: True if folder exists or was created successfully
    """
    if folder_path.exists() and folder_path.is_dir():
        return True
    
    if DRY_RUN:
        return True
    
    try:
        folder_path.mkdir(parents=True, exist_ok=True)
        return True
    except OSError:
        return False


def get_folder_size(folder_path: Path) -> int:
    """
    Calculate the total size of all files in a folder.
    
    Args:
        folder_path (Path): Path to the folder
        
    Returns:
        int: Total size in bytes
    """
    total_size = 0
    
    try:
        for item in folder_path.rglob('*'):
            if item.is_file():
                try:
                    total_size += item.stat().st_size
                except (OSError, PermissionError):
                    continue
    except (OSError, PermissionError):
        pass
    
    return total_size


def clean_empty_folders(base_directory: str, 
                       exclude_folders: Optional[Set[str]] = None) -> List[Path]:
    """
    Remove empty folders from the directory structure.
    
    Args:
        base_directory (str): Base directory to clean
        exclude_folders (Set[str], optional): Folder names to exclude from cleaning
        
    Returns:
        List[Path]: List of removed folder paths
    """
    if exclude_folders is None:
        exclude_folders = set()
    
    base_path = Path(base_directory)
    removed_folders = []
    
    if DRY_RUN:
        return removed_folders
    
    # Get all subdirectories, sorted by depth (deepest first)
    all_dirs = [d for d in base_path.rglob('*') if d.is_dir()]
    all_dirs.sort(key=lambda x: len(x.parts), reverse=True)
    
    for folder in all_dirs:
        # Skip excluded folders
        if folder.name in exclude_folders:
            continue
        
        try:
            # Check if folder is empty
            if not any(folder.iterdir()):
                folder.rmdir()
                removed_folders.append(folder)
        except (OSError, PermissionError):
            # Can't access or remove folder, skip it
            continue
    
    return removed_folders


def get_folder_structure(base_directory: str, max_depth: int = 3) -> dict:
    """
    Get the folder structure as a nested dictionary.
    
    Args:
        base_directory (str): Base directory to analyze
        max_depth (int): Maximum depth to traverse
        
    Returns:
        dict: Nested dictionary representing the folder structure
    """
    base_path = Path(base_directory)
    
    def _build_tree(path: Path, current_depth: int = 0) -> dict:
        if current_depth >= max_depth or not path.is_dir():
            return {}
        
        tree = {}
        
        try:
            for item in sorted(path.iterdir()):
                if item.is_dir():
                    tree[item.name] = {
                        'type': 'folder',
                        'path': str(item),
                        'children': _build_tree(item, current_depth + 1)
                    }
        except PermissionError:
            pass
        
        return tree
    
    return _build_tree(base_path)


def validate_directory_path(directory_path: str) -> bool:
    """
    Validate that a directory path is suitable for file organization.
    
    Args:
        directory_path (str): Path to validate
        
    Returns:
        bool: True if the directory is valid and writable
    """
    path = Path(directory_path)
    
    # Check if path exists
    if not path.exists():
        return False
    
    # Check if it's a directory
    if not path.is_dir():
        return False
    
    # Check if we have write permissions
    if not os.access(path, os.W_OK):
        return False
    
    return True