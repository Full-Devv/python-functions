"""
Logging utilities for the file organizer.
"""

import logging
import sys
from datetime import datetime
from pathlib import Path
from config import LOG_LEVEL, LOG_TO_FILE, LOG_FILE_NAME


def setup_logger(name="FileOrganizer"):
    """
    Set up and configure the logger.
    
    Args:
        name (str): Name of the logger
        
    Returns:
        logging.Logger: Configured logger instance
    """
    logger = logging.getLogger(name)
    
    # Clear any existing handlers to avoid duplication
    logger.handlers.clear()
    
    # Set logging level
    level = getattr(logging, LOG_LEVEL.upper(), logging.INFO)
    logger.setLevel(level)
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # File handler (if enabled)
    if LOG_TO_FILE:
        log_file = Path(LOG_FILE_NAME)
        file_handler = logging.FileHandler(log_file, mode='a', encoding='utf-8')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger


def log_operation_summary(logger, moved_files, created_folders, errors):
    """
    Log a summary of the organization operation.
    
    Args:
        logger: Logger instance
        moved_files (dict): Dictionary of moved files by category
        created_folders (list): List of created folder paths
        errors (list): List of error messages
    """
    logger.info("=" * 50)
    logger.info("FILE ORGANIZATION SUMMARY")
    logger.info("=" * 50)
    
    total_moved = sum(len(files) for files in moved_files.values())
    logger.info(f"Total files processed: {total_moved}")
    logger.info(f"Folders created: {len(created_folders)}")
    logger.info(f"Errors encountered: {len(errors)}")
    
    if moved_files:
        logger.info("\nFiles moved by category:")
        for category, files in moved_files.items():
            if files:
                logger.info(f"  {category}: {len(files)} files")
    
    if created_folders:
        logger.info(f"\nFolders created:")
        for folder in created_folders:
            logger.info(f"  {folder}")
    
    if errors:
        logger.warning(f"\nErrors encountered:")
        for error in errors:
            logger.warning(f"  {error}")
    
    logger.info("=" * 50)