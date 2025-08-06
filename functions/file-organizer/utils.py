"""
Utility functions for the file organizer.
"""

import os
import hashlib
from pathlib import Path
from typing import List, Dict, Tuple, Optional
from datetime import datetime, timedelta


def format_file_size(size_bytes: int) -> str:
    """
    Format file size in human-readable format.
    
    Args:
        size_bytes (int): Size in bytes
        
    Returns:
        str: Formatted size string
    """
    if size_bytes == 0:
        return "0 B"
    
    size_names = ["B", "KB", "MB", "GB", "TB"]
    size_index = 0
    size = float(size_bytes)
    
    while size >= 1024.0 and size_index < len(size_names) - 1:
        size /= 1024.0
        size_index += 1
    
    if size_index == 0:
        return f"{int(size)} {size_names[size_index]}"
    else:
        return f"{size:.1f} {size_names[size_index]}"


def get_file_hash(file_path: Path, hash_algorithm: str = "md5") -> Optional[str]:
    """
    Calculate hash of a file for duplicate detection.
    
    Args:
        file_path (Path): Path to the file
        hash_algorithm (str): Hash algorithm to use ('md5', 'sha1', 'sha256')
        
    Returns:
        Optional[str]: File hash or None if error occurred
    """
    try:
        hash_func = hashlib.new(hash_algorithm)
        
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_func.update(chunk)
        
        return hash_func.hexdigest()
        
    except (OSError, PermissionError, ValueError):
        return None


def find_duplicate_files(files: List[Path]) -> Dict[str, List[Path]]:
    """
    Find duplicate files based on their content hash.
    
    Args:
        files (List[Path]): List of file paths to check
        
    Returns:
        Dict[str, List[Path]]: Dictionary with hashes as keys and duplicate files as values
    """
    file_hashes = {}
    duplicates = {}
    
    for file_path in files:
        file_hash = get_file_hash(file_path)
        
        if file_hash is None:
            continue
        
        if file_hash in file_hashes:
            # Found a duplicate
            if file_hash not in duplicates:
                duplicates[file_hash] = [file_hashes[file_hash]]
            duplicates[file_hash].append(file_path)
        else:
            file_hashes[file_hash] = file_path
    
    return duplicates


def get_oldest_and_newest_files(files: List[Path]) -> Tuple[Optional[Path], Optional[Path]]:
    """
    Find the oldest and newest files by modification time.
    
    Args:
        files (List[Path]): List of file paths
        
    Returns:
        Tuple[Optional[Path], Optional[Path]]: Oldest and newest files
    """
    if not files:
        return None, None
    
    oldest_file = None
    newest_file = None
    oldest_time = float('inf')
    newest_time = 0
    
    for file_path in files:
        try:
            mtime = file_path.stat().st_mtime
            
            if mtime < oldest_time:
                oldest_time = mtime
                oldest_file = file_path
            
            if mtime > newest_time:
                newest_time = mtime
                newest_file = file_path
                
        except (OSError, PermissionError):
            continue
    
    return oldest_file, newest_file


def filter_files_by_date(files: List[Path], 
                        start_date: Optional[datetime] = None,
                        end_date: Optional[datetime] = None) -> List[Path]:
    """
    Filter files by their modification date.
    
    Args:
        files (List[Path]): List of file paths
        start_date (datetime, optional): Start date filter
        end_date (datetime, optional): End date filter
        
    Returns:
        List[Path]: Filtered list of files
    """
    filtered_files = []
    
    for file_path in files:
        try:
            mtime = datetime.fromtimestamp(file_path.stat().st_mtime)
            
            # Apply date filters
            if start_date and mtime < start_date:
                continue
            
            if end_date and mtime > end_date:
                continue
            
            filtered_files.append(file_path)
            
        except (OSError, PermissionError):
            continue
    
    return filtered_files


def get_files_older_than(files: List[Path], days: int) -> List[Path]:
    """
    Get files that are older than specified number of days.
    
    Args:
        files (List[Path]): List of file paths
        days (int): Number of days
        
    Returns:
        List[Path]: Files older than specified days
    """
    cutoff_date = datetime.now() - timedelta(days=days)
    return filter_files_by_date(files, end_date=cutoff_date)


def create_backup_name(file_path: Path) -> Path:
    """
    Create a backup filename with timestamp.
    
    Args:
        file_path (Path): Original file path
        
    Returns:
        Path: Backup file path
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    stem = file_path.stem
    suffix = file_path.suffix
    
    backup_name = f"{stem}_backup_{timestamp}{suffix}"
    return file_path.parent / backup_name


def safe_filename(filename: str) -> str:
    """
    Create a safe filename by removing/replacing invalid characters.
    
    Args:
        filename (str): Original filename
        
    Returns:
        str: Safe filename
    """
    # Characters not allowed in filenames on Windows/Linux/macOS
    invalid_chars = '<>:"/\\|?*'
    
    safe_name = filename
    for char in invalid_chars:
        safe_name = safe_name.replace(char, '_')
    
    # Remove leading/trailing spaces and dots
    safe_name = safe_name.strip(' .')
    
    # Ensure filename is not empty
    if not safe_name:
        safe_name = "unnamed_file"
    
    # Limit length to 255 characters (common filesystem limit)
    if len(safe_name) > 255:
        name_part = safe_name[:200]
        ext_part = safe_name[-50:] if '.' in safe_name[-50:] else ""
        safe_name = name_part + "..." + ext_part
    
    return safe_name


def get_directory_statistics(directory_path: str) -> Dict[str, any]:
    """
    Get comprehensive statistics about a directory.
    
    Args:
        directory_path (str): Path to the directory
        
    Returns:
        Dict[str, any]: Dictionary containing various statistics
    """
    directory = Path(directory_path)
    
    if not directory.exists() or not directory.is_dir():
        return {}
    
    stats = {
        'total_files': 0,
        'total_size': 0,
        'file_types': {},
        'largest_file': None,
        'largest_file_size': 0,
        'oldest_file': None,
        'newest_file': None,
        'subdirectories': 0,
        'average_file_size': 0
    }
    
    try:
        files = []
        
        for item in directory.rglob('*'):
            if item.is_file():
                try:
                    file_size = item.stat().st_size
                    file_ext = item.suffix.lower()
                    
                    stats['total_files'] += 1
                    stats['total_size'] += file_size
                    
                    # Track file types
                    if file_ext in stats['file_types']:
                        stats['file_types'][file_ext] += 1
                    else:
                        stats['file_types'][file_ext] = 1
                    
                    # Track largest file
                    if file_size > stats['largest_file_size']:
                        stats['largest_file'] = item
                        stats['largest_file_size'] = file_size
                    
                    files.append(item)
                    
                except (OSError, PermissionError):
                    continue
                    
            elif item.is_dir() and item != directory:
                stats['subdirectories'] += 1
        
        # Calculate average file size
        if stats['total_files'] > 0:
            stats['average_file_size'] = stats['total_size'] / stats['total_files']
        
        # Find oldest and newest files
        if files:
            stats['oldest_file'], stats['newest_file'] = get_oldest_and_newest_files(files)
    
    except (OSError, PermissionError):
        pass
    
    return stats


def validate_file_operation(source: Path, destination: Path) -> List[str]:
    """
    Validate if a file operation (move/copy) can be performed.
    
    Args:
        source (Path): Source file path
        destination (Path): Destination path
        
    Returns:
        List[str]: List of validation error messages
    """
    errors = []
    
    # Check source file
    if not source.exists():
        errors.append(f"Source file does not exist: {source}")
    elif not source.is_file():
        errors.append(f"Source is not a file: {source}")
    elif not os.access(source, os.R_OK):
        errors.append(f"No read permission for source file: {source}")
    
    # Check destination directory
    dest_dir = destination.parent
    if not dest_dir.exists():
        errors.append(f"Destination directory does not exist: {dest_dir}")
    elif not dest_dir.is_dir():
        errors.append(f"Destination parent is not a directory: {dest_dir}")
    elif not os.access(dest_dir, os.W_OK):
        errors.append(f"No write permission for destination directory: {dest_dir}")
    
    # Check if destination file already exists
    if destination.exists():
        errors.append(f"Destination file already exists: {destination}")
    
    return errors