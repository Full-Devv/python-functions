"""
launch_gui.py - GUI Application Launcher

This file serves as the main entry point for the GUI version of the shopping cart system.
It handles initialization, error handling, and provides a clean way to start the application.
"""

import tkinter as tk
from tkinter import messagebox
import sys
import os

# Add the current directory to Python path to import our modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from gui_main import ShoppingCartGUI
    from gui_components import create_menu_bar
except ImportError as e:
    print(f"Error importing GUI modules: {e}")
    print("Make sure all required files are in the same directory:")
    print("- item.py")
    print("- discount.py") 
    print("- shopping_cart.py")
    print("- cart_manager.py")
    print("- gui_main.py")
    print("- gui_components.py")
    sys.exit(1)


class ShoppingCartApp:
    """Main application class that integrates all GUI components."""
    
    def __init__(self):
        """Initialize the application."""
        self.root = None
        self.gui = None
        self.setup_application()
    
    def setup_application(self):
        """Set up the main application window and components."""
        try:
            # Create main window
            self.root = tk.Tk()
            self.root.title("Shopping Cart System")
            self.root.geometry("1200x800")
            self.root.minsize(900, 600)
            
            # Set application icon (if available)
            try:
                # This would set an icon if you have one
                # self.root.iconbitmap('cart_icon.ico')
                pass
            except:
                pass  # Icon file not found, continue without it
            
            # Initialize the main GUI
            self.gui = ShoppingCartGUI(self.root)
            
            # Create and set menu bar
            menubar = create_menu_bar(self.root, self.gui)
            self.root.config(menu=menubar)
            
            # Configure window closing behavior
            self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
            
            # Center the window on screen
            self.center_window()
            
            # Set up error handling
            self.root.report_callback_exception = self.handle_exception
            
        except Exception as e:
            self.show_startup_error(e)
            sys.exit(1)
    
    def center_window(self):
        """Center the application window on the screen."""
        self.root.update_idletasks()
        
        # Get screen dimensions
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # Get window dimensions
        window_width = self.root.winfo_reqwidth()
        window_height = self.root.winfo_reqheight()
        
        # Calculate center position
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        
        # Set window position
        self.root.geometry(f"+{x}+{y}")
    
    def handle_exception(self, exc_type, exc_value, exc_traceback):
        """Handle uncaught exceptions in the GUI."""
        error_msg = f"An unexpected error occurred:\n\n{exc_type.__name__}: {exc_value}"
        
        # Log the error (in a real app, you'd log to a file)
        print(f"GUI Error: {error_msg}")
        
        # Show user-friendly error dialog
        messagebox.showerror("Error", error_msg)
    
    def show_startup_error(self, exception):
        """Show error dialog for startup errors."""
        error_msg = f"Failed to start the application:\n\n{str(exception)}"
        
        # Create a simple error window if tkinter is available
        try:
            root = tk.Tk()
            root.withdraw()  # Hide the main window
            messagebox.showerror("Startup Error", error_msg)
            root.destroy()
        except:
            # If even basic tkinter fails, print to console
            print(error_msg)
    
    def on_closing(self):
        """Handle application closing."""
        if self.gui and not self.gui.cart_manager.cart.is_empty():
            # Ask user if they want to save before closing
            if messagebox.askyesno("Confirm Exit", 
                                 "You have items in your cart. Do you want to exit without saving?"):
                self.root.destroy()
        else:
            self.root.destroy()
    
    def run(self):
        """Start the application main loop."""
        if self.root:
            try:
                print("Starting Shopping Cart System...")
                print("GUI Interface loaded successfully!")
                self.root.mainloop()
            except KeyboardInterrupt:
                print("\nApplication interrupted by user")
            except Exception as e:
                self.handle_exception(type(e), e, None)
            finally:
                print("Shopping Cart System closed")


def check_dependencies():
    """Check if all required dependencies are available."""
    required_modules = ['tkinter', 'tkinter.ttk']
    missing_modules = []
    
    for module in required_modules:
        try:
            __import__(module)
        except ImportError:
            missing_modules.append(module)
    
    if missing_modules:
        print("Missing required modules:")
        for module in missing_modules:
            print(f"  - {module}")
        print("\nPlease install the missing modules and try again.")
        return False
    
    return True


def show_welcome_message():
    """Show welcome message and basic usage instructions."""
    print("=" * 60)
    print("SHOPPING CART SYSTEM - GUI VERSION")
    print("=" * 60)
    print("Welcome to the Shopping Cart System!")
    print()
    print("Features:")
    print("• Add and manage items in your cart")
    print("• Apply various types of discounts")
    print("• View detailed analytics and statistics")
    print("• Generate formatted receipts")
    print("• Perform bulk operations")
    print("• Search and filter items")
    print()
    print("Navigation:")
    print("• Use the tabs to access different features")
    print("• Check the Tools menu for advanced features")
    print("• View Help > User Guide for detailed instructions")
    print()
    print("Starting application...")
    print("=" * 60)


def main():
    """Main entry point for the GUI application."""
    # Show welcome message
    show_welcome_message()
    
    # Check dependencies
    if not check_dependencies():
        input("Press Enter to exit...")
        return
    
    try:
        # Create and run the application
        app = ShoppingCartApp()
        app.run()
        
    except Exception as e:
        print(f"Fatal error: {e}")
        input("Press Enter to exit...")


if __name__ == "__main__":
    main()