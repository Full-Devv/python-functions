# File Organizer

A comprehensive Python application that automatically organizes files in directories by categorizing them based on file extensions and moving them into organized folder structures.

## Features

- **Automatic file categorization** based on file extensions
- **Configurable categories** with easy-to-modify settings
- **Dry run mode** to preview changes before execution
- **Duplicate file handling** with multiple strategies
- **Date-based subfolder organization** (optional)
- **Comprehensive logging** with file and console output
- **Recursive directory scanning**
- **Safe file operations** with validation and error handling
- **Clean, modular code** split across multiple files for easy maintenance

## Project Structure

```
file_organizer/
├── main.py              # Main application entry point
├── gui.py               # Graphical user interface
├── run_gui.py           # GUI launcher script
├── config.py            # Configuration settings
├── logger.py            # Logging utilities
├── file_scanner.py      # Directory scanning functions
├── file_categorizer.py  # File categorization logic
├── folder_manager.py    # Folder creation and management
├── file_mover.py        # File moving operations
├── utils.py             # Utility functions
├── requirements.txt     # Dependencies (none needed)
└── README.md           # This documentation
```

## Installation

1. Clone or download the project files
2. Ensure you have Python 3.6+ installed
3. No external dependencies required - uses only Python standard library

## Quick Start

### GUI Mode (Recommended)

```bash
# Launch the graphical interface
python run_gui.py

# Or use the main script with GUI flag
python main.py --gui
```

### Command Line Mode

```bash
# Organize files in the default directory (usually Downloads)
python main.py

# Organize files in a specific directory
python main.py -d /path/to/your/directory

# Preview what would happen without actually moving files
python main.py --dry-run

# Include subdirectories in the scan
python main.py --recursive
```

### Advanced Usage

```bash
# Skip duplicate files instead of renaming them
python main.py --duplicates skip

# Overwrite duplicate files
python main.py --duplicates overwrite

# Combine options
python main.py -d /Users/john/Desktop --recursive --dry-run
```

## Configuration

Edit `config.py` to customize the behavior:

### File Categories

Add or modify file categories and their extensions:

```python
FILE_CATEGORIES = {
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Videos": [".mp4", ".avi", ".mkv"],
    # Add your custom categories here
}
```

### Other Settings

- `DEFAULT_TARGET_DIR`: Default directory to organize
- `USE_DATE_SUBFOLDERS`: Create YYYY-MM subfolders
- `DRY_RUN`: Global dry run mode
- `MIN_FILE_SIZE`: Minimum file size to process
- `IGNORE_FILES`: Files to skip

## File Categories

The organizer comes with predefined categories:

- **Documents**: PDF, Word, text files, etc.
- **Images**: Photos and graphics in various formats
- **Videos**: Movie and video files
- **Audio**: Music and sound files
- **Archives**: ZIP, RAR, and other compressed files
- **Code**: Programming and markup files
- **Spreadsheets**: Excel, CSV, and other data files
- **Presentations**: PowerPoint and similar files
- **Executables**: Application and installer files
- **Miscellaneous**: Files that don't fit other categories

## Usage Examples

### Example 1: Basic Organization

```python
from main import FileOrganizer

# Create organizer instance
organizer = FileOrganizer("/path/to/messy/folder")

# Organize files
success = organizer.organize_files()
```

### Example 2: Preview Mode

```python
organizer = FileOrganizer("/path/to/folder", dry_run=True)
organizer.preview_organization()
```

### Example 3: Custom Categories

```python
from file_categorizer import create_custom_category

# Add a new category for design files
create_custom_category("Design", [".psd", ".ai", ".sketch", ".fig"])
```

## User Interface

### Graphical Interface (GUI)

The application includes a user-friendly graphical interface built with tkinter:

**Features:**
- **Directory selection** with browse button
- **Real-time preview** of file organization
- **Interactive options** for scan mode and duplicate handling
- **Progress tracking** with progress bar and status updates
- **Live logging** of operations
- **Tree view** showing categorized files with statistics

**To launch the GUI:**
```bash
python run_gui.py
```

### Command Line Interface

For automation and scripting, use the command line interface:

```bash
python main.py [options]
```

## Command Line Options

| Option | Description |
|--------|-------------|
| `-d, --directory` | Directory to organize (default: Downloads) |
| `-r, --recursive` | Scan subdirectories recursively |
| `--dry-run` | Preview without moving files |
| `--duplicates` | Handle duplicates: rename, skip, or overwrite |
| `--preview` | Same as --dry-run |
| `--gui` | Launch graphical user interface |

## Logging

The application provides comprehensive logging:

- **Console output**: Real-time progress and status
- **Log file**: Detailed operation history (optional)
- **Operation summary**: Statistics and results

Log files are created as `file_organizer.log` and include:
- Files moved by category
- Folders created
- Errors encountered
- Operation timestamps

## Safety Features

- **Dry run mode**: Test operations without making changes
- **File validation**: Check permissions and file accessibility
- **Duplicate handling**: Multiple strategies for existing files
- **Error handling**: Graceful handling of permission and I/O errors
- **Backup naming**: Automatic unique names for duplicates

## Error Handling

The application handles various error conditions:

- Permission denied errors
- File not found errors
- Disk space issues
- Invalid file paths
- Network drive disconnections

## Customization

### Adding New File Types

1. Edit `config.py`
2. Add extensions to existing categories or create new ones:

```python
FILE_CATEGORIES["MyCategory"] = [".ext1", ".ext2"]
```

### Custom Duplicate Handling

Modify the `move_file()` function in `file_mover.py` to implement custom duplicate handling logic.

### Date-Based Organization

Enable date-based subfolders in `config.py`:

```python
USE_DATE_SUBFOLDERS = True
```

This creates folders like:
```
Documents/
  2024-01/
  2024-02/
Images/
  2024-01/
  2024-02/
```

## Troubleshooting

### Common Issues

1. **Permission Denied**: Run with appropriate permissions or change target directory
2. **Files Not Moving**: Check if files are in use by other applications
3. **Categories Not Working**: Verify file extensions in `config.py`

### Debug Mode

Enable debug logging in `config.py`:

```python
LOG_LEVEL = "DEBUG"
```

## Contributing

The modular design makes it easy to contribute:

1. **config.py**: Add new configuration options
2. **file_categorizer.py**: Improve categorization logic
3. **file_scanner.py**: Enhance file discovery
4. **file_mover.py**: Add new file operation methods
5. **utils.py**: Add utility functions

## License

This project is provided as-is for educational and personal use.

## Support

For issues and questions:
1. Check the log files for detailed error information
2. Verify file permissions and disk space
3. Test with dry run mode first
4. Review configuration settings

---

**Note**: Always test with dry run mode first, especially when organizing important files!