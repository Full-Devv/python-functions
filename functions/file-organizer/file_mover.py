"""
File moving functionality for the file organizer.
"""

import shutil
from pathlib import Path
from typing import Dict, List, Tuple, Optional
from config import DRY_RUN
from folder_manager import create_category_folder


def move_file(source_path: Path, destination_folder: Path, 
             handle_duplicates: str = "rename") -> Tuple[bool, str, Optional[Path]]:
    """
    Move a single file to a destination folder.
    
    Args:
        source_path (Path): Source file path
        destination_folder (Path): Destination folder path
        handle_duplicates (str): How to handle duplicate files ("rename", "skip", "overwrite")
        
    Returns:
        Tuple[bool, str, Optional[Path]]: Success status, message, and final file path
    """
    if DRY_RUN:
        final_path = destination_folder / source_path.name
        return True, f"DRY RUN: Would move {source_path} to {final_path}", final_path
    
    try:
        # Ensure destination folder exists
        destination_folder.mkdir(parents=True, exist_ok=True)
        
        # Determine final destination path
        destination_path = destination_folder / source_path.name
        
        # Handle duplicate files
        if destination_path.exists():
            if handle_duplicates == "skip":
                return False, f"Skipped (already exists): {source_path.name}", None
            elif handle_duplicates == "rename":
                destination_path = _get_unique_filename(destination_path)
            elif handle_duplicates == "overwrite":
                pass  # Will overwrite in the move operation
            else:
                return False, f"Unknown duplicate handling method: {handle_duplicates}", None
        
        # Perform the move
        final_path = shutil.move(str(source_path), str(destination_path))
        return True, f"Moved: {source_path.name} → {destination_folder.name}", Path(final_path)
        
    except PermissionError as e:
        return False, f"Permission denied: {source_path.name} - {str(e)}", None
    except OSError as e:
        return False, f"Failed to move: {source_path.name} - {str(e)}", None
    except Exception as e:
        return False, f"Unexpected error: {source_path.name} - {str(e)}", None


def move_files_by_category(files_by_category: Dict[str, List[Path]], 
                          base_directory: str,
                          handle_duplicates: str = "rename") -> Tuple[Dict[str, List[Path]], List[str]]:
    """
    Move files organized by category to their respective folders.
    
    Args:
        files_by_category (Dict[str, List[Path]]): Files grouped by category
        base_directory (str): Base directory where category folders will be created
        handle_duplicates (str): How to handle duplicate files
        
    Returns:
        Tuple[Dict[str, List[Path]], List[str]]: Successfully moved files and error messages
    """
    moved_files = {}
    errors = []
    
    for category, files in files_by_category.items():
        moved_files[category] = []
        
        if not files:
            continue
        
        for file_path in files:
            try:
                # Get file modification date for potential date-based folders
                from file_scanner import get_file_info
                _, _, file_date = get_file_info(file_path)
                
                # Create or get category folder
                destination_folder = create_category_folder(
                    base_directory, category, file_date
                )
                
                # Move the file
                success, message, final_path = move_file(
                    file_path, destination_folder, handle_duplicates
                )
                
                if success and final_path:
                    moved_files[category].append(final_path)
                else:
                    errors.append(f"{category}: {message}")
                    
            except Exception as e:
                errors.append(f"{category}: Unexpected error moving {file_path.name} - {str(e)}")
    
    return moved_files, errors


def batch_move_files(file_operations: List[Tuple[Path, Path]], 
                    handle_duplicates: str = "rename") -> Tuple[List[Path], List[str]]:
    """
    Perform a batch move operation for multiple files.
    
    Args:
        file_operations (List[Tuple[Path, Path]]): List of (source, destination_folder) tuples
        handle_duplicates (str): How to handle duplicate files
        
    Returns:
        Tuple[List[Path], List[str]]: Successfully moved files and error messages
    """
    moved_files = []
    errors = []
    
    for source_path, destination_folder in file_operations:
        success, message, final_path = move_file(source_path, destination_folder, handle_duplicates)
        
        if success and final_path:
            moved_files.append(final_path)
        else:
            errors.append(message)
    
    return moved_files, errors


def undo_move_operation(moved_files: Dict[str, List[Path]], 
                       original_directory: str) -> Tuple[List[Path], List[str]]:
    """
    Undo a move operation by moving files back to their original directory.
    
    Args:
        moved_files (Dict[str, List[Path]]): Files that were moved, grouped by category
        original_directory (str): Original directory to move files back to
        
    Returns:
        Tuple[List[Path], List[str]]: Successfully restored files and error messages
    """
    if DRY_RUN:
        return [], ["Cannot undo operations in dry run mode"]
    
    restored_files = []
    errors = []
    original_path = Path(original_directory)
    
    for category, files in moved_files.items():
        for file_path in files:
            try:
                # Move file back to original directory
                original_file_path = original_path / file_path.name
                
                # Handle potential duplicates in original directory
                if original_file_path.exists():
                    original_file_path = _get_unique_filename(original_file_path)
                
                restored_path = shutil.move(str(file_path), str(original_file_path))
                restored_files.append(Path(restored_path))
                
            except (OSError, PermissionError) as e:
                errors.append(f"Failed to restore {file_path.name}: {str(e)}")
    
    return restored_files, errors


def _get_unique_filename(file_path: Path) -> Path:
    """
    Generate a unique filename by adding a number suffix.
    
    Args:
        file_path (Path): Original file path
        
    Returns:
        Path: Unique file path with number suffix if needed
    """
    if not file_path.exists():
        return file_path
    
    base_name = file_path.stem
    extension = file_path.suffix
    parent_dir = file_path.parent
    
    counter = 1
    while True:
        new_name = f"{base_name}_{counter}{extension}"
        new_path = parent_dir / new_name
        
        if not new_path.exists():
            return new_path
        
        counter += 1
        
        # Safety check to prevent infinite loop
        if counter > 9999:
            raise ValueError(f"Could not generate unique filename for {file_path}")


def copy_file(source_path: Path, destination_folder: Path,
             handle_duplicates: str = "rename") -> Tuple[bool, str, Optional[Path]]:
    """
    Copy a single file to a destination folder (instead of moving).
    
    Args:
        source_path (Path): Source file path
        destination_folder (Path): Destination folder path
        handle_duplicates (str): How to handle duplicate files
        
    Returns:
        Tuple[bool, str, Optional[Path]]: Success status, message, and final file path
    """
    if DRY_RUN:
        final_path = destination_folder / source_path.name
        return True, f"DRY RUN: Would copy {source_path} to {final_path}", final_path
    
    try:
        # Ensure destination folder exists
        destination_folder.mkdir(parents=True, exist_ok=True)
        
        # Determine final destination path
        destination_path = destination_folder / source_path.name
        
        # Handle duplicate files
        if destination_path.exists():
            if handle_duplicates == "skip":
                return False, f"Skipped (already exists): {source_path.name}", None
            elif handle_duplicates == "rename":
                destination_path = _get_unique_filename(destination_path)
            elif handle_duplicates == "overwrite":
                pass  # Will overwrite in the copy operation
        
        # Perform the copy
        final_path = shutil.copy2(str(source_path), str(destination_path))
        return True, f"Copied: {source_path.name} → {destination_folder.name}", Path(final_path)
        
    except PermissionError as e:
        return False, f"Permission denied: {source_path.name} - {str(e)}", None
    except OSError as e:
        return False, f"Failed to copy: {source_path.name} - {str(e)}", None
    except Exception as e:
        return False, f"Unexpected error: {source_path.name} - {str(e)}", None


def validate_move_operation(files_by_category: Dict[str, List[Path]], 
                           base_directory: str) -> List[str]:
    """
    Validate a move operation before executing it.
    
    Args:
        files_by_category (Dict[str, List[Path]]): Files grouped by category
        base_directory (str): Base directory for the operation
        
    Returns:
        List[str]: List of validation error messages
    """
    errors = []
    base_path = Path(base_directory)
    
    # Check if base directory exists and is writable
    if not base_path.exists():
        errors.append(f"Base directory does not exist: {base_directory}")
        return errors
    
    if not base_path.is_dir():
        errors.append(f"Base path is not a directory: {base_directory}")
        return errors
    
    # Check write permissions
    import os
    if not os.access(base_path, os.W_OK):
        errors.append(f"No write permission for directory: {base_directory}")
    
    # Check individual files
    for category, files in files_by_category.items():
        for file_path in files:
            if not file_path.exists():
                errors.append(f"File does not exist: {file_path}")
            elif not file_path.is_file():
                errors.append(f"Path is not a file: {file_path}")
            elif not os.access(file_path, os.R_OK):
                errors.append(f"No read permission for file: {file_path}")
    
    return errors


def get_move_preview(files_by_category: Dict[str, List[Path]], 
                    base_directory: str) -> Dict[str, Dict[str, any]]:
    """
    Generate a preview of what the move operation would do.
    
    Args:
        files_by_category (Dict[str, List[Path]]): Files grouped by category
        base_directory (str): Base directory for the operation
        
    Returns:
        Dict[str, Dict[str, any]]: Preview information by category
    """
    preview = {}
    
    for category, files in files_by_category.items():
        if not files:
            continue
            
        total_size = 0
        file_list = []
        
        for file_path in files:
            try:
                file_size = file_path.stat().st_size
                total_size += file_size
                
                # Get file modification date for potential date-based folders
                from file_scanner import get_file_info
                _, _, file_date = get_file_info(file_path)
                
                # Determine destination folder
                destination_folder = create_category_folder(
                    base_directory, category, file_date
                )
                
                file_info = {
                    'name': file_path.name,
                    'size': file_size,
                    'source': str(file_path),
                    'destination': str(destination_folder / file_path.name),
                    'date': file_date
                }
                file_list.append(file_info)
                
            except (OSError, PermissionError):
                continue
        
        preview[category] = {
            'file_count': len(file_list),
            'total_size': total_size,
            'files': file_list[:10],  # Limit to first 10 files for preview
            'has_more': len(file_list) > 10
        }
    
    return preview


def create_operation_report(moved_files: Dict[str, List[Path]], 
                           errors: List[str]) -> str:
    """
    Create a text report of the file organization operation.
    
    Args:
        moved_files (Dict[str, List[Path]]): Successfully moved files by category
        errors (List[str]): List of error messages
        
    Returns:
        str: Formatted operation report
    """
    from datetime import datetime
    from utils import format_file_size
    
    report_lines = []
    report_lines.append("FILE ORGANIZATION REPORT")
    report_lines.append("=" * 50)
    report_lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_lines.append("")
    
    # Summary statistics
    total_files = sum(len(files) for files in moved_files.values())
    total_categories = len([cat for cat, files in moved_files.items() if files])
    
    report_lines.append("SUMMARY")
    report_lines.append("-" * 20)
    report_lines.append(f"Total files processed: {total_files}")
    report_lines.append(f"Categories used: {total_categories}")
    report_lines.append(f"Errors encountered: {len(errors)}")
    report_lines.append("")
    
    # Details by category
    if moved_files:
        report_lines.append("DETAILS BY CATEGORY")
        report_lines.append("-" * 30)
        
        for category, files in moved_files.items():
            if not files:
                continue
                
            # Calculate total size for this category
            total_size = 0
            for file_path in files:
                try:
                    total_size += file_path.stat().st_size
                except (OSError, PermissionError):
                    continue
            
            report_lines.append(f"\n{category}:")
            report_lines.append(f"  Files: {len(files)}")
            report_lines.append(f"  Total size: {format_file_size(total_size)}")
            
            # List first few files
            for i, file_path in enumerate(files[:5]):
                report_lines.append(f"  - {file_path.name}")
            
            if len(files) > 5:
                report_lines.append(f"  ... and {len(files) - 5} more files")
    
    # Errors section
    if errors:
        report_lines.append("\nERRORS")
        report_lines.append("-" * 20)
        for error in errors:
            report_lines.append(f"  • {error}")
    
    report_lines.append("\n" + "=" * 50)
    
    return "\n".join(report_lines)


def save_operation_backup(files_by_category: Dict[str, List[Path]], 
                         base_directory: str) -> Optional[Path]:
    """
    Save a backup file containing the original file locations.
    This can be used to undo the operation if needed.
    
    Args:
        files_by_category (Dict[str, List[Path]]): Files grouped by category
        base_directory (str): Base directory for the operation
        
    Returns:
        Optional[Path]: Path to the backup file, or None if failed
    """
    if DRY_RUN:
        return None
    
    try:
        import json
        from datetime import datetime
        
        backup_data = {
            'timestamp': datetime.now().isoformat(),
            'base_directory': base_directory,
            'file_mappings': {}
        }
        
        for category, files in files_by_category.items():
            file_mappings = []
            for file_path in files:
                # Get file modification date for potential date-based folders
                from file_scanner import get_file_info
                _, _, file_date = get_file_info(file_path)
                
                # Determine destination folder
                destination_folder = create_category_folder(
                    base_directory, category, file_date
                )
                
                mapping = {
                    'original_path': str(file_path),
                    'destination_folder': str(destination_folder),
                    'filename': file_path.name,
                    'category': category
                }
                file_mappings.append(mapping)
            
            backup_data['file_mappings'][category] = file_mappings
        
        # Save backup file
        backup_filename = f"file_organizer_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        backup_path = Path(base_directory) / backup_filename
        
        with open(backup_path, 'w', encoding='utf-8') as f:
            json.dump(backup_data, f, indent=2, ensure_ascii=False)
        
        return backup_path
        
    except Exception:
        return None


def restore_from_backup(backup_file_path: Path) -> Tuple[List[Path], List[str]]:
    """
    Restore files from a backup file created by save_operation_backup.
    
    Args:
        backup_file_path (Path): Path to the backup JSON file
        
    Returns:
        Tuple[List[Path], List[str]]: Successfully restored files and error messages
    """
    if DRY_RUN:
        return [], ["Cannot restore files in dry run mode"]
    
    restored_files = []
    errors = []
    
    try:
        import json
        
        with open(backup_file_path, 'r', encoding='utf-8') as f:
            backup_data = json.load(f)
        
        base_directory = backup_data['base_directory']
        
        for category, file_mappings in backup_data['file_mappings'].items():
            for mapping in file_mappings:
                try:
                    # Current file location (in organized folder)
                    current_path = Path(mapping['destination_folder']) / mapping['filename']
                    
                    # Original location
                    original_path = Path(mapping['original_path'])
                    
                    if current_path.exists():
                        # Move file back to original location
                        if original_path.exists():
                            # Handle duplicate at original location
                            original_path = _get_unique_filename(original_path)
                        
                        # Ensure original directory exists
                        original_path.parent.mkdir(parents=True, exist_ok=True)
                        
                        restored_path = shutil.move(str(current_path), str(original_path))
                        restored_files.append(Path(restored_path))
                    else:
                        errors.append(f"File not found: {current_path}")
                        
                except Exception as e:
                    errors.append(f"Failed to restore {mapping['filename']}: {str(e)}")
    
    except Exception as e:
        errors.append(f"Failed to read backup file: {str(e)}")
    
    return restored_files, errors