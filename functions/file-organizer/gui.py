"""
Graphical User Interface for the File Organizer.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import queue
import os
from pathlib import Path
from typing import Optional

# Import our modules
from config import DEFAULT_TARGET_DIR, FILE_CATEGORIES, MISC_FOLDER
from main import FileOrganizer
from file_scanner import scan_directory, count_files_by_extension
from file_categorizer import categorize_files, get_category_stats
from utils import format_file_size, get_directory_statistics


class FileOrganizerGUI:
    """Graphical User Interface for the File Organizer."""
    
    def __init__(self, root):
        """Initialize the GUI."""
        self.root = root
        self.root.title("File Organizer")
        self.root.geometry("800x700")
        self.root.minsize(600, 500)
        
        # Variables
        self.target_directory = tk.StringVar(value=DEFAULT_TARGET_DIR)
        self.recursive_scan = tk.BooleanVar(value=False)
        self.dry_run_mode = tk.BooleanVar(value=True)
        self.duplicate_handling = tk.StringVar(value="rename")
        
        # Queue for thread communication
        self.message_queue = queue.Queue()
        
        # Current operation state
        self.is_organizing = False
        self.organizer = None
        
        # Setup GUI
        self.setup_ui()
        self.check_queue()
    
    def setup_ui(self):
        """Setup the user interface."""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="File Organizer", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Directory selection
        self.setup_directory_selection(main_frame, row=1)
        
        # Options
        self.setup_options(main_frame, row=2)
        
        # Preview area
        self.setup_preview_area(main_frame, row=3)
        
        # Control buttons
        self.setup_control_buttons(main_frame, row=4)
        
        # Progress bar
        self.setup_progress_area(main_frame, row=5)
        
        # Log area
        self.setup_log_area(main_frame, row=6)
        
        # Status bar
        self.setup_status_bar(main_frame, row=7)
    
    def setup_directory_selection(self, parent, row):
        """Setup directory selection widgets."""
        # Directory frame
        dir_frame = ttk.LabelFrame(parent, text="Target Directory", padding="10")
        dir_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        dir_frame.columnconfigure(1, weight=1)
        
        # Directory entry
        ttk.Label(dir_frame, text="Directory:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        
        self.dir_entry = ttk.Entry(dir_frame, textvariable=self.target_directory, width=50)
        self.dir_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 5))
        
        # Browse button
        browse_btn = ttk.Button(dir_frame, text="Browse", command=self.browse_directory)
        browse_btn.grid(row=0, column=2, sticky=tk.W)
        
        # Directory info
        self.dir_info_label = ttk.Label(dir_frame, text="", foreground="gray")
        self.dir_info_label.grid(row=1, column=0, columnspan=3, sticky=tk.W, pady=(5, 0))
        
        # Update directory info when path changes
        self.target_directory.trace('w', self.update_directory_info)
        self.update_directory_info()
    
    def setup_options(self, parent, row):
        """Setup options widgets."""
        options_frame = ttk.LabelFrame(parent, text="Options", padding="10")
        options_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Recursive scan
        recursive_check = ttk.Checkbutton(options_frame, text="Scan subdirectories recursively",
                                         variable=self.recursive_scan)
        recursive_check.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        # Dry run mode
        dry_run_check = ttk.Checkbutton(options_frame, text="Dry run (preview only)",
                                       variable=self.dry_run_mode)
        dry_run_check.grid(row=1, column=0, sticky=tk.W, pady=(0, 5))
        
        # Duplicate handling
        ttk.Label(options_frame, text="Duplicate files:").grid(row=2, column=0, sticky=tk.W, pady=(5, 0))
        
        duplicate_frame = ttk.Frame(options_frame)
        duplicate_frame.grid(row=3, column=0, sticky=tk.W, pady=(0, 5))
        
        ttk.Radiobutton(duplicate_frame, text="Rename", variable=self.duplicate_handling,
                       value="rename").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        ttk.Radiobutton(duplicate_frame, text="Skip", variable=self.duplicate_handling,
                       value="skip").grid(row=0, column=1, sticky=tk.W, padx=(0, 10))
        ttk.Radiobutton(duplicate_frame, text="Overwrite", variable=self.duplicate_handling,
                       value="overwrite").grid(row=0, column=2, sticky=tk.W)
    
    def setup_preview_area(self, parent, row):
        """Setup preview area widgets."""
        preview_frame = ttk.LabelFrame(parent, text="Preview", padding="10")
        preview_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        preview_frame.columnconfigure(0, weight=1)
        preview_frame.rowconfigure(1, weight=1)
        parent.rowconfigure(row, weight=1)
        
        # Preview button
        preview_btn = ttk.Button(preview_frame, text="Scan Directory", command=self.scan_directory)
        preview_btn.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        # Preview tree
        self.setup_preview_tree(preview_frame)
    
    def setup_preview_tree(self, parent):
        """Setup the preview treeview."""
        # Tree frame with scrollbars
        tree_frame = ttk.Frame(parent)
        tree_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        tree_frame.columnconfigure(0, weight=1)
        tree_frame.rowconfigure(0, weight=1)
        
        # Treeview
        columns = ("Category", "Count", "Size", "Extensions")
        self.preview_tree = ttk.Treeview(tree_frame, columns=columns, show="tree headings", height=10)
        
        # Configure columns
        self.preview_tree.heading("#0", text="File Organization Preview")
        self.preview_tree.heading("Category", text="Category")
        self.preview_tree.heading("Count", text="Files")
        self.preview_tree.heading("Size", text="Total Size")
        self.preview_tree.heading("Extensions", text="Extensions")
        
        self.preview_tree.column("#0", width=200)
        self.preview_tree.column("Category", width=120)
        self.preview_tree.column("Count", width=80)
        self.preview_tree.column("Size", width=100)
        self.preview_tree.column("Extensions", width=200)
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.preview_tree.yview)
        h_scrollbar = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL, command=self.preview_tree.xview)
        
        self.preview_tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Grid layout
        self.preview_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        v_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        h_scrollbar.grid(row=1, column=0, sticky=(tk.W, tk.E))
    
    def setup_control_buttons(self, parent, row):
        """Setup control buttons."""
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=row, column=0, columnspan=3, pady=(0, 10))
        
        # Organize button
        self.organize_btn = ttk.Button(button_frame, text="Organize Files", 
                                      command=self.organize_files, style="Accent.TButton")
        self.organize_btn.grid(row=0, column=0, padx=(0, 10))
        
        # Stop button
        self.stop_btn = ttk.Button(button_frame, text="Stop", command=self.stop_organization,
                                  state=tk.DISABLED)
        self.stop_btn.grid(row=0, column=1, padx=(0, 10))
        
        # Clear log button
        clear_btn = ttk.Button(button_frame, text="Clear Log", command=self.clear_log)
        clear_btn.grid(row=0, column=2)
    
    def setup_progress_area(self, parent, row):
        """Setup progress area widgets."""
        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(parent, variable=self.progress_var, 
                                           mode='determinate', length=400)
        self.progress_bar.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Progress label
        self.progress_label = ttk.Label(parent, text="Ready")
        self.progress_label.grid(row=row+1, column=0, columnspan=3, sticky=tk.W, pady=(0, 10))
    
    def setup_log_area(self, parent, row):
        """Setup log area widgets."""
        log_frame = ttk.LabelFrame(parent, text="Operation Log", padding="10")
        log_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        parent.rowconfigure(row, weight=1)
        
        # Log text area
        self.log_text = scrolledtext.ScrolledText(log_frame, height=8, wrap=tk.WORD)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    
    def setup_status_bar(self, parent, row):
        """Setup status bar."""
        self.status_label = ttk.Label(parent, text="Ready", relief=tk.SUNKEN)
        self.status_label.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
    
    def browse_directory(self):
        """Open directory browser dialog."""
        directory = filedialog.askdirectory(initialdir=self.target_directory.get(),
                                           title="Select Directory to Organize")
        if directory:
            self.target_directory.set(directory)
    
    def update_directory_info(self, *args):
        """Update directory information display."""
        directory = self.target_directory.get()
        
        if not directory or not Path(directory).exists():
            self.dir_info_label.config(text="Directory does not exist")
            return
        
        try:
            stats = get_directory_statistics(directory)
            if stats:
                info_text = (f"Files: {stats['total_files']} | "
                           f"Size: {format_file_size(stats['total_size'])} | "
                           f"Subdirs: {stats['subdirectories']}")
                self.dir_info_label.config(text=info_text)
            else:
                self.dir_info_label.config(text="Unable to read directory")
        except Exception:
            self.dir_info_label.config(text="Error reading directory")
    
    def scan_directory(self):
        """Scan directory and show preview."""
        directory = self.target_directory.get()
        
        if not Path(directory).exists():
            messagebox.showerror("Error", "Directory does not exist")
            return
        
        try:
            self.update_status("Scanning directory...")
            self.progress_bar.config(mode='indeterminate')
            self.progress_bar.start()
            
            # Clear previous results
            for item in self.preview_tree.get_children():
                self.preview_tree.delete(item)
            
            # Scan files
            files = scan_directory(directory, recursive=self.recursive_scan.get())
            
            if not files:
                self.log_message("No files found to organize.")
                self.update_status("No files found")
                self.progress_bar.stop()
                self.progress_bar.config(mode='determinate')
                return
            
            # Categorize files
            categorized_files = categorize_files(files)
            stats = get_category_stats(categorized_files)
            
            # Populate tree
            total_files = sum(len(files) for files in categorized_files.values())
            total_size = sum(stat['total_size_bytes'] for stat in stats.values())
            
            # Root item
            root_item = self.preview_tree.insert("", "end", text="Organization Preview",
                                                values=("All Categories", total_files, 
                                                       format_file_size(total_size), ""))
            
            # Category items
            for category, files_list in categorized_files.items():
                if not files_list:
                    continue
                
                # Get extensions for this category
                extensions = set()
                for file_path in files_list[:10]:  # Show first 10 extensions
                    ext = file_path.suffix.lower()
                    if ext:
                        extensions.add(ext)
                
                ext_text = ", ".join(sorted(extensions))
                if len(files_list) > 10 and len(extensions) >= 10:
                    ext_text += ", ..."
                
                category_stats = stats[category]
                self.preview_tree.insert(root_item, "end", text=f"📁 {category}",
                                       values=(category, 
                                             category_stats['file_count'],
                                             format_file_size(category_stats['total_size_bytes']),
                                             ext_text))
            
            # Expand root
            self.preview_tree.item(root_item, open=True)
            
            self.log_message(f"Scan complete: {total_files} files found in {len(categorized_files)} categories")
            self.update_status(f"Scan complete: {total_files} files")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error scanning directory: {str(e)}")
            self.log_message(f"Error scanning directory: {str(e)}")
            self.update_status("Scan failed")
        
        finally:
            self.progress_bar.stop()
            self.progress_bar.config(mode='determinate')
    
    def organize_files(self):
        """Start file organization in a separate thread."""
        if self.is_organizing:
            return
        
        directory = self.target_directory.get()
        if not Path(directory).exists():
            messagebox.showerror("Error", "Directory does not exist")
            return
        
        # Confirm if not in dry run mode
        if not self.dry_run_mode.get():
            result = messagebox.askyesno("Confirm", 
                                       "This will move files in the selected directory. Continue?")
            if not result:
                return
        
        # Start organization thread
        self.is_organizing = True
        self.organize_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        
        thread = threading.Thread(target=self._organize_thread)
        thread.daemon = True
        thread.start()
    
    def _organize_thread(self):
        """Organization thread function."""
        try:
            self.message_queue.put(("status", "Starting organization..."))
            self.message_queue.put(("log", "Starting file organization"))
            
            # Create organizer
            organizer = FileOrganizer(self.target_directory.get(), 
                                    dry_run=self.dry_run_mode.get())
            
            # Run organization
            success = organizer.organize_files(
                recursive=self.recursive_scan.get(),
                handle_duplicates=self.duplicate_handling.get()
            )
            
            if success:
                self.message_queue.put(("status", "Organization completed successfully"))
                self.message_queue.put(("log", "File organization completed successfully!"))
                if not self.dry_run_mode.get():
                    self.message_queue.put(("scan", None))  # Trigger rescan
            else:
                self.message_queue.put(("status", "Organization completed with errors"))
                self.message_queue.put(("log", "File organization completed with some errors"))
        
        except Exception as e:
            self.message_queue.put(("status", f"Organization failed: {str(e)}"))
            self.message_queue.put(("log", f"Error during organization: {str(e)}"))
        
        finally:
            self.message_queue.put(("finished", None))
    
    def stop_organization(self):
        """Stop the current organization (placeholder for future implementation)."""
        # Note: Stopping mid-operation would require more complex thread management
        self.log_message("Stop requested (will complete current operation)")
    
    def check_queue(self):
        """Check message queue for updates from worker thread."""
        try:
            while True:
                message_type, message = self.message_queue.get_nowait()
                
                if message_type == "status":
                    self.update_status(message)
                elif message_type == "log":
                    self.log_message(message)
                elif message_type == "scan":
                    self.scan_directory()
                elif message_type == "finished":
                    self.is_organizing = False
                    self.organize_btn.config(state=tk.NORMAL)
                    self.stop_btn.config(state=tk.DISABLED)
                    self.progress_var.set(0)
                
        except queue.Empty:
            pass
        
        # Schedule next check
        self.root.after(100, self.check_queue)
    
    def update_status(self, message):
        """Update status bar."""
        self.status_label.config(text=message)
        self.progress_label.config(text=message)
    
    def log_message(self, message):
        """Add message to log area."""
        from datetime import datetime
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
    
    def clear_log(self):
        """Clear the log area."""
        self.log_text.delete(1.0, tk.END)


def main():
    """Main function to run the GUI."""
    root = tk.Tk()
    
    # Configure style
    style = ttk.Style()
    
    # Try to use a modern theme
    available_themes = style.theme_names()
    if 'clam' in available_themes:
        style.theme_use('clam')
    elif 'vista' in available_themes:
        style.theme_use('vista')
    
    app = FileOrganizerGUI(root)
    
    try:
        root.mainloop()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()