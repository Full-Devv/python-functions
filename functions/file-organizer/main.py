"""
Main entry point for the File Organizer application.
"""

import sys
import argparse
from pathlib import Path
from typing import Optional

# Import our modules
from config import DEFAULT_TARGET_DIR, DRY_RUN
from logger import setup_logger, log_operation_summary
from file_scanner import scan_directory, filter_files_by_size, count_files_by_extension
from file_categorizer import categorize_files, get_category_stats
from folder_manager import create_folders_for_categories, validate_directory_path, clean_empty_folders
from file_mover import move_files_by_category, validate_move_operation


class FileOrganizer:
    """Main file organizer class."""
    
    def __init__(self, target_directory: Optional[str] = None, dry_run: bool = False):
        """
        Initialize the file organizer.
        
        Args:
            target_directory (str, optional): Directory to organize
            dry_run (bool): Whether to run in dry run mode
        """
        self.target_directory = target_directory or DEFAULT_TARGET_DIR
        self.dry_run = dry_run
        self.logger = setup_logger()
        
        # Override global dry run setting if specified
        if dry_run:
            import config
            config.DRY_RUN = True
    
    def organize_files(self, recursive: bool = False, 
                      handle_duplicates: str = "rename") -> bool:
        """
        Organize files in the target directory.
        
        Args:
            recursive (bool): Whether to scan subdirectories
            handle_duplicates (str): How to handle duplicate files
            
        Returns:
            bool: True if organization was successful
        """
        try:
            self.logger.info(f"Starting file organization in: {self.target_directory}")
            self.logger.info(f"Dry run mode: {self.dry_run}")
            
            # Validate target directory
            if not validate_directory_path(self.target_directory):
                self.logger.error(f"Invalid target directory: {self.target_directory}")
                return False
            
            # Scan for files
            self.logger.info("Scanning for files...")
            files = scan_directory(self.target_directory, recursive=recursive)
            
            if not files:
                self.logger.info("No files found to organize.")
                return True
            
            # Filter files by size
            files = filter_files_by_size(files)
            self.logger.info(f"Found {len(files)} files to process")
            
            # Show extension statistics
            ext_counts = count_files_by_extension(files)
            self.logger.info("File extensions found:")
            for ext, count in sorted(ext_counts.items()):
                self.logger.info(f"  {ext}: {count} files")
            
            # Categorize files
            self.logger.info("Categorizing files...")
            categorized_files = categorize_files(files)
            
            # Show category statistics
            stats = get_category_stats(categorized_files)
            self.logger.info("Files by category:")
            for category, category_stats in stats.items():
                count = category_stats['file_count']
                size_mb = category_stats['total_size_mb']
                self.logger.info(f"  {category}: {count} files ({size_mb} MB)")
            
            # Validate move operation
            validation_errors = validate_move_operation(categorized_files, self.target_directory)
            if validation_errors:
                self.logger.error("Validation errors found:")
                for error in validation_errors:
                    self.logger.error(f"  {error}")
                return False
            
            # Create category folders
            categories = list(categorized_files.keys())
            created_folders = create_folders_for_categories(self.target_directory, categories)
            self.logger.info(f"Created/verified {len(created_folders)} category folders")
            
            # Move files
            self.logger.info("Moving files to category folders...")
            moved_files, errors = move_files_by_category(
                categorized_files, self.target_directory, handle_duplicates
            )
            
            # Clean up empty folders (only if not in dry run mode)
            if not self.dry_run:
                self.logger.info("Cleaning up empty folders...")
                removed_folders = clean_empty_folders(self.target_directory)
                if removed_folders:
                    self.logger.info(f"Removed {len(removed_folders)} empty folders")
            
            # Log summary
            log_operation_summary(self.logger, moved_files, created_folders, errors)
            
            if errors:
                self.logger.warning(f"Organization completed with {len(errors)} errors")
                return False
            else:
                self.logger.info("File organization completed successfully!")
                return True
                
        except Exception as e:
            self.logger.error(f"Unexpected error during organization: {str(e)}")
            return False
    
    def preview_organization(self) -> None:
        """Preview what the organization would do without actually moving files."""
        original_dry_run = self.dry_run
        self.dry_run = True
        
        import config
        config.DRY_RUN = True
        
        self.logger.info("PREVIEW MODE - No files will be moved")
        self.organize_files()
        
        # Restore original dry run setting
        self.dry_run = original_dry_run
        config.DRY_RUN = original_dry_run


def create_argument_parser():
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        description="Organize files in a directory by categorizing them into folders",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                           # Organize files in default directory
  python main.py -d /path/to/directory     # Organize files in specific directory
  python main.py --recursive               # Include subdirectories
  python main.py --dry-run                 # Preview without moving files
  python main.py --duplicates skip         # Skip duplicate files
        """
    )
    
    parser.add_argument(
        '-d', '--directory',
        type=str,
        default=DEFAULT_TARGET_DIR,
        help=f'Directory to organize (default: {DEFAULT_TARGET_DIR})'
    )
    
    parser.add_argument(
        '-r', '--recursive',
        action='store_true',
        help='Scan subdirectories recursively'
    )
    
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Preview what would be done without actually moving files'
    )
    
    parser.add_argument(
        '--duplicates',
        choices=['rename', 'skip', 'overwrite'],
        default='rename',
        help='How to handle duplicate files (default: rename)'
    )
    
    parser.add_argument(
        '--preview',
        action='store_true',
        help='Preview organization without moving files (same as --dry-run)'
    )
    
    return parser


def main():
    """Main function."""
    parser = create_argument_parser()
    
    # Add GUI option
    parser.add_argument(
        '--gui',
        action='store_true',
        help='Launch graphical user interface'
    )
    
    args = parser.parse_args()
    
    # Launch GUI if requested
    if args.gui:
        try:
            from gui import main as gui_main
            gui_main()
            return
        except ImportError:
            print("GUI not available. Please ensure tkinter is installed.")
            sys.exit(1)
    
    # Set dry run mode
    dry_run = args.dry_run or args.preview or DRY_RUN
    
    # Create organizer instance
    organizer = FileOrganizer(args.directory, dry_run=dry_run)
    
    try:
        if args.preview:
            organizer.preview_organization()
        else:
            success = organizer.organize_files(
                recursive=args.recursive,
                handle_duplicates=args.duplicates
            )
            
            if not success:
                sys.exit(1)
                
    except KeyboardInterrupt:
        print("\nOperation cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()