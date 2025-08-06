"""
Calculator Application Main Entry Point
Connects the calculator logic and GUI components together.
Demonstrates clean architecture with proper separation of concerns.
"""

import tkinter as tk
import sys
from pathlib import Path

# Add current directory to path to import our modules
sys.path.append(str(Path(__file__).parent))

# Import our custom modules
from calculator_logic import Calculator
from calculator_gui import CalculatorGUI


class CalculatorApp:
    """
    Main application class that orchestrates the calculator components.
    Handles initialization and configuration of the complete application.
    """
    
    def __init__(self, config: dict = None):
        """
        Initialize the calculator application.
        
        Args:
            config (dict, optional): Configuration options for the application
        """
        # Default configuration
        self.config = {
            'title': 'Advanced Calculator',
            'width': 600,
            'height': 700,
            'resizable': True,
            'theme': 'clam',
            'icon_path': None,  # Path to application icon
            **(config or {})  # Merge with provided config
        }
        
        # Initialize components
        self.root = None
        self.calculator = None
        self.gui = None
        
        self.setup_application()
    
    def setup_application(self) -> None:
        """Setup the complete application with all components."""
        # Create main window
        self.root = tk.Tk()
        
        # Configure window properties
        self.configure_window()
        
        # Create calculator logic instance
        self.calculator = Calculator()
        
        # Create GUI with calculator instance
        self.gui = CalculatorGUI(
            parent_widget=self.root,
            calculator_instance=self.calculator,
            is_main_window=True,
            **self.config
        )
        
        # Setup application-level event handlers
        self.setup_app_events()
    
    def configure_window(self) -> None:
        """Configure main window properties."""
        # Set window icon if provided
        if self.config.get('icon_path'):
            try:
                self.root.iconbitmap(self.config['icon_path'])
            except tk.TclError:
                pass  # Icon file not found or invalid
        
        # Configure window closing behavior
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Set minimum window size
        self.root.minsize(400, 500)
    
    def setup_app_events(self) -> None:
        """Setup application-level event handlers."""
        # Bind global shortcuts
        self.root.bind('<Control-n>', self.new_calculator_window)
        self.root.bind('<F1>', self.show_help)
        
        # Handle window state changes
        self.root.bind('<Configure>', self.on_window_configure)
    
    def on_closing(self) -> None:
        """Handle application closing."""
        try:
            # Save any settings or cleanup here if needed
            self.root.quit()
            self.root.destroy()
        except Exception as e:
            print(f"Error during shutdown: {e}")
            sys.exit(1)
    
    def on_window_configure(self, event) -> None:
        """Handle window configuration changes."""
        # Only handle main window events
        if event.widget == self.root:
            # Could save window size/position here
            pass
    
    def new_calculator_window(self, event=None) -> None:
        """Create a new calculator window."""
        new_window = tk.Toplevel(self.root)
        new_window.title("Calculator - New Window")
        
        # Create new calculator instance for the new window
        new_calculator = Calculator()
        new_gui = CalculatorGUI(
            parent_widget=new_window,
            calculator_instance=new_calculator,
            is_main_window=True,
            title="Calculator - New Window",
            width=500,
            height=600
        )
    
    def show_help(self, event=None) -> None:
        """Show help dialog with keyboard shortcuts."""
        help_text = """
Calculator Keyboard Shortcuts:

Calculation:
• Enter / Numpad Enter - Calculate result
• Ctrl+C - Clear all inputs
• Ctrl+H - Clear history

Window Controls:
• Esc / F11 - Toggle fullscreen
• Alt+Enter - Toggle fullscreen
• Ctrl+N - New calculator window
• Ctrl+Q - Quit application

Operations Available:
• Add (+)
• Subtract (−)
• Multiply (×)
• Divide (÷)
• Power (^)

Tips:
• Use Tab to navigate between inputs
• History shows last 100 calculations
• Numbers are automatically formatted for display
        """
        
        help_window = tk.Toplevel(self.root)
        help_window.title("Calculator Help")
        help_window.geometry("400x500")
        help_window.resizable(False, False)
        
        # Center the help window
        help_window.transient(self.root)
        help_window.grab_set()
        
        # Create help content
        frame = tk.Frame(help_window, padx=20, pady=20)
        frame.pack(fill=tk.BOTH, expand=True)
        
        text_widget = tk.Text(
            frame, 
            wrap=tk.WORD, 
            font=('Arial', 10),
            state=tk.DISABLED
        )
        text_widget.pack(fill=tk.BOTH, expand=True)
        
        # Insert help text
        text_widget.config(state=tk.NORMAL)
        text_widget.insert(tk.END, help_text.strip())
        text_widget.config(state=tk.DISABLED)
        
        # Close button
        close_button = tk.Button(
            frame,
            text="Close",
            command=help_window.destroy,
            font=('Arial', 10)
        )
        close_button.pack(pady=(10, 0))
        
        # Focus and center
        help_window.focus()
        
        # Center on parent
        x = self.root.winfo_x() + (self.root.winfo_width() // 2) - 200
        y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 250
        help_window.geometry(f"+{x}+{y}")
    
    def run(self) -> None:
        """Start the application main loop."""
        try:
            print("Starting Calculator Application...")
            print("Press F1 for help, Ctrl+N for new window")
            self.root.mainloop()
        except KeyboardInterrupt:
            print("\nApplication interrupted by user")
            self.on_closing()
        except Exception as e:
            print(f"Application error: {e}")
            self.on_closing()


def create_calculator_app(config: dict = None) -> CalculatorApp:
    """
    Factory function to create a calculator application.
    
    Args:
        config (dict, optional): Configuration options
        
    Returns:
        CalculatorApp: Configured calculator application instance
    """
    return CalculatorApp(config)


def main():
    """
    Main entry point for the calculator application.
    Handles command line arguments and application startup.
    """
    # Configuration options
    app_config = {
        'title': 'Advanced Python Calculator',
        'width': 600,
        'height': 750,
        'theme': 'clam',
        'resizable': True
    }
    
    # Handle command line arguments
    if len(sys.argv) > 1:
        if '--windowed' in sys.argv:
            app_config['fullscreen'] = False
        if '--theme' in sys.argv:
            theme_index = sys.argv.index('--theme') + 1
            if theme_index < len(sys.argv):
                app_config['theme'] = sys.argv[theme_index]
    
    # Create and run application
    try:
        app = create_calculator_app(app_config)
        app.run()
    except Exception as e:
        print(f"Failed to start application: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()