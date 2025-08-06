"""
File categorization functionality for the file organizer.
"""

from pathlib import Path
from typing import Dict, List, Optional
from config import FILE_CATEGORIES, MISC_FOLDER


def categorize_file(file_path: Path) -> str:
    """
    Categorize a file based on its extension.
    
    Args:
        file_path (Path): Path to the file
        
    Returns:
        str: Category name for the file
    """
    extension = file_path.suffix.lower()
    
    # Check each category for matching extension
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
    
    # If no category matches, return miscellaneous
    return MISC_FOLDER


def categorize_files(files: List[Path]) -> Dict[str, List[Path]]:
    """
    Categorize a list of files into groups.
    
    Args:
        files (List[Path]): List of file paths to categorize
        
    Returns:
        Dict[str, List[Path]]: Dictionary with categories as keys and file lists as values
    """
    categorized = {}
    
    for file_path in files:
        category = categorize_file(file_path)
        
        if category not in categorized:
            categorized[category] = []
        
        categorized[category].append(file_path)
    
    return categorized


def get_category_for_extension(extension: str) -> str:
    """
    Get the category for a specific file extension.
    
    Args:
        extension (str): File extension (with or without leading dot)
        
    Returns:
        str: Category name
    """
    # Ensure extension starts with dot and is lowercase
    if not extension.startswith('.'):
        extension = '.' + extension
    extension = extension.lower()
    
    # Search through categories
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
    
    return MISC_FOLDER


def get_extensions_for_category(category: str) -> List[str]:
    """
    Get all file extensions for a specific category.
    
    Args:
        category (str): Category name
        
    Returns:
        List[str]: List of file extensions for the category
    """
    return FILE_CATEGORIES.get(category, [])


def add_extension_to_category(extension: str, category: str) -> bool:
    """
    Add a new extension to an existing category.
    
    Args:
        extension (str): File extension to add
        category (str): Category to add the extension to
        
    Returns:
        bool: True if successfully added, False if category doesn't exist
    """
    if category not in FILE_CATEGORIES:
        return False
    
    # Ensure extension starts with dot and is lowercase
    if not extension.startswith('.'):
        extension = '.' + extension
    extension = extension.lower()
    
    if extension not in FILE_CATEGORIES[category]:
        FILE_CATEGORIES[category].append(extension)
    
    return True


def create_custom_category(category_name: str, extensions: List[str]) -> None:
    """
    Create a new custom category with specified extensions.
    
    Args:
        category_name (str): Name of the new category
        extensions (List[str]): List of file extensions for the category
    """
    # Normalize extensions
    normalized_extensions = []
    for ext in extensions:
        if not ext.startswith('.'):
            ext = '.' + ext
        normalized_extensions.append(ext.lower())
    
    FILE_CATEGORIES[category_name] = normalized_extensions


def get_category_stats(categorized_files: Dict[str, List[Path]]) -> Dict[str, Dict[str, int]]:
    """
    Get statistics about categorized files.
    
    Args:
        categorized_files (Dict[str, List[Path]]): Categorized files dictionary
        
    Returns:
        Dict[str, Dict[str, int]]: Statistics including file count and total size per category
    """
    stats = {}
    
    for category, files in categorized_files.items():
        file_count = len(files)
        total_size = 0
        
        for file_path in files:
            try:
                total_size += file_path.stat().st_size
            except (OSError, PermissionError):
                continue
        
        stats[category] = {
            'file_count': file_count,
            'total_size_bytes': total_size,
            'total_size_mb': round(total_size / (1024 * 1024), 2)
        }
    
    return stats


def list_all_categories() -> List[str]:
    """
    Get a list of all available categories.
    
    Returns:
        List[str]: List of category names
    """
    categories = list(FILE_CATEGORIES.keys())
    categories.append(MISC_FOLDER)
    return sorted(categories)