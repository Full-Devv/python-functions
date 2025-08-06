"""
Calculator GUI Module
User interface for the calculator using tkinter.
Handles all GUI logic and user interactions.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional, Dict, Any


class CalculatorGUI:
    """
    GUI interface for the calculator.
    Handles all user interface logic and delegates calculations to Calculator class.
    """
    
    def __init__(self, parent_widget, calculator_instance, 
                 is_main_window: bool = True, **config):
        """
        Initialize the calculator GUI.
        
        Args:
            parent_widget: Any tkinter widget (tk.Tk, tk.Toplevel, tk.Frame, etc.)
            calculator_instance: Instance of Calculator class for business logic
            is_main_window (bool): Whether this widget controls window properties
            **config: Additional configuration options
        """
        self.parent = parent_widget
        self.calculator = calculator_instance
        self.is_main_window = is_main_window
        self.is_fullscreen = True  # Track fullscreen state
        
        # Configuration with defaults
        self.config = {
            'title': 'Clean Calculator',
            'width': 500,
            'height': 600,
            'resizable': True,
            'theme': 'clam',
            **config  # Allow overriding defaults
        }
        
        # Initialize GUI
        if self.is_main_window:
            self.setup_window()
        self.create_widgets()
        self.setup_layout()
        self.setup_keybindings()
    
    def setup_window(self) -> None:
        """Configure the main window properties."""
        self.parent.title(self.config['title'])
        
        # Start in fullscreen mode
        self.make_fullscreen()
        
        # Configure style
        style = ttk.Style()
        style.theme_use(self.config['theme'])
    
    def create_widgets(self) -> None:
        """Create all GUI widgets."""
        # Main frame
        self.main_frame = ttk.Frame(self.parent, padding="20")
        
        # Title with instructions
        title_text = "Calculator - Press ESC or F11 to toggle fullscreen"
        self.title_label = ttk.Label(
            self.main_frame, 
            text=title_text, 
            font=('Arial', 16, 'bold')
        )
        
        # Input frame
        self.input_frame = ttk.LabelFrame(
            self.main_frame, 
            text="Input", 
            padding="15"
        )
        
        # First number input
        self.num1_label = ttk.Label(self.input_frame, text="First Number:")
        self.num1_entry = ttk.Entry(
            self.input_frame, 
            width=25, 
            font=('Arial', 12)
        )
        
        # Operation selection
        self.operation_label = ttk.Label(self.input_frame, text="Operation:")
        self.operation_var = tk.StringVar(value="add")
        
        # Get available operations from calculator
        available_ops = list(self.calculator.get_available_operations().keys())
        self.operation_combo = ttk.Combobox(
            self.input_frame,
            textvariable=self.operation_var,
            values=available_ops,
            state="readonly",
            width=23,
            font=('Arial', 12)
        )
        
        # Second number input
        self.num2_label = ttk.Label(self.input_frame, text="Second Number:")
        self.num2_entry = ttk.Entry(
            self.input_frame, 
            width=25, 
            font=('Arial', 12)
        )
        
        # Button frame
        self.button_frame = ttk.Frame(self.main_frame)
        
        # Calculate button
        self.calculate_button = ttk.Button(
            self.button_frame,
            text="Calculate",
            command=self.perform_calculation,
            style='Accent.TButton'
        )
        
        # Clear button
        self.clear_button = ttk.Button(
            self.button_frame,
            text="Clear All",
            command=self.clear_inputs
        )
        
        # Toggle fullscreen button
        self.fullscreen_button = ttk.Button(
            self.button_frame,
            text="Toggle Fullscreen",
            command=self.toggle_fullscreen
        )
        
        # Result frame
        self.result_frame = ttk.LabelFrame(
            self.main_frame, 
            text="Result", 
            padding="15"
        )
        
        # Result display
        self.result_var = tk.StringVar(value="Enter numbers and select operation")
        self.result_label = ttk.Label(
            self.result_frame,
            textvariable=self.result_var,
            font=('Arial', 14, 'bold'),
            foreground='blue',
            wraplength=400
        )
        
        # History frame
        self.history_frame = ttk.LabelFrame(
            self.main_frame, 
            text="Calculation History", 
            padding="15"
        )
        
        # History listbox with scrollbar
        self.history_listbox = tk.Listbox(
            self.history_frame,
            height=8,
            font=('Arial', 10),
            selectmode=tk.SINGLE
        )
        
        self.history_scrollbar = ttk.Scrollbar(
            self.history_frame,
            orient=tk.VERTICAL,
            command=self.history_listbox.yview
        )
        self.history_listbox.configure(yscrollcommand=self.history_scrollbar.set)
        
        # Clear history button
        self.clear_history_button = ttk.Button(
            self.history_frame,
            text="Clear History",
            command=self.clear_history
        )
    
    def setup_layout(self) -> None:
        """Arrange widgets using grid layout manager."""
        # Configure root grid weights
        if self.is_main_window:
            self.parent.columnconfigure(0, weight=1)
            self.parent.rowconfigure(0, weight=1)
        
        # Main frame
        self.main_frame.grid(
            row=0, column=0, 
            sticky=(tk.W, tk.E, tk.N, tk.S), 
            padx=10, pady=10
        )
        self.main_frame.columnconfigure(0, weight=1)
        self.main_frame.rowconfigure(4, weight=1)  # History frame expands
        
        # Title
        self.title_label.grid(
            row=0, column=0, 
            pady=(0, 20), 
            sticky=(tk.W, tk.E)
        )
        
        # Input frame
        self.input_frame.grid(
            row=1, column=0, 
            sticky=(tk.W, tk.E), 
            pady=(0, 15)
        )
        self.input_frame.columnconfigure(1, weight=1)
        
        # Input widgets layout
        self.num1_label.grid(row=0, column=0, sticky=tk.W, pady=(0, 8))
        self.num1_entry.grid(
            row=0, column=1, 
            sticky=(tk.W, tk.E), 
            pady=(0, 8), 
            padx=(15, 0)
        )
        
        self.operation_label.grid(row=1, column=0, sticky=tk.W, pady=(0, 8))
        self.operation_combo.grid(
            row=1, column=1, 
            sticky=(tk.W, tk.E), 
            pady=(0, 8), 
            padx=(15, 0)
        )
        
        self.num2_label.grid(row=2, column=0, sticky=tk.W)
        self.num2_entry.grid(
            row=2, column=1, 
            sticky=(tk.W, tk.E), 
            padx=(15, 0)
        )
        
        # Button frame
        self.button_frame.grid(row=2, column=0, pady=15)
        
        # Buttons layout
        self.calculate_button.grid(row=0, column=0, padx=(0, 10))
        self.clear_button.grid(row=0, column=1, padx=(0, 10))
        self.fullscreen_button.grid(row=0, column=2)
        
        # Result frame
        self.result_frame.grid(
            row=3, column=0, 
            sticky=(tk.W, tk.E), 
            pady=(0, 15)
        )
        self.result_frame.columnconfigure(0, weight=1)
        self.result_label.grid(row=0, column=0, sticky=(tk.W, tk.E))
        
        # History frame
        self.history_frame.grid(
            row=4, column=0, 
            sticky=(tk.W, tk.E, tk.N, tk.S)
        )
        self.history_frame.columnconfigure(0, weight=1)
        self.history_frame.rowconfigure(0, weight=1)
        
        # History widgets layout
        self.history_listbox.grid(
            row=0, column=0, 
            sticky=(tk.W, tk.E, tk.N, tk.S), 
            pady=(0, 10)
        )
        self.history_scrollbar.grid(
            row=0, column=1, 
            sticky=(tk.N, tk.S), 
            pady=(0, 10)
        )
        self.clear_history_button.grid(row=1, column=0, columnspan=2)
    
    def setup_keybindings(self) -> None:
        """Setup keyboard shortcuts and event bindings."""
        if not self.is_main_window:
            return
        
        # Calculation shortcuts
        self.parent.bind('<Return>', lambda event: self.perform_calculation())
        self.parent.bind('<KP_Enter>', lambda event: self.perform_calculation())
        
        # Fullscreen controls
        self.parent.bind('<Escape>', self.toggle_fullscreen)
        self.parent.bind('<F11>', self.toggle_fullscreen)
        self.parent.bind('<Alt-Return>', self.toggle_fullscreen)
        
        # Clear shortcuts
        self.parent.bind('<Control-c>', lambda event: self.clear_inputs())
        self.parent.bind('<Control-h>', lambda event: self.clear_history())
        self.parent.bind('<Control-q>', lambda event: self.parent.quit())
        
        # Focus management
        self.num1_entry.focus()
    
    def perform_calculation(self) -> None:
        """Handle calculation request and update display."""
        try:
            # Get and validate input values
            num1_str = self.num1_entry.get().strip()
            num2_str = self.num2_entry.get().strip()
            operation = self.operation_var.get()
            
            # Input validation
            if not num1_str or not num2_str:
                self.show_error("Please enter both numbers")
                return
            
            if not self.calculator.is_valid_number(num1_str):
                self.show_error("First number is not valid")
                self.num1_entry.focus()
                return
            
            if not self.calculator.is_valid_number(num2_str):
                self.show_error("Second number is not valid")
                self.num2_entry.focus()
                return
            
            # Convert to float and calculate
            num1 = float(num1_str)
            num2 = float(num2_str)
            
            result = self.calculator.calculate(operation, num1, num2)
            
            # Display result and update history
            self.display_result(num1, num2, operation, result)
            self.add_to_history(num1, num2, operation, result)
            
            # Focus first input for next calculation
            self.num1_entry.select_range(0, tk.END)
            self.num1_entry.focus()
            
        except ZeroDivisionError as e:
            self.show_error(str(e))
        except ValueError as e:
            self.show_error(str(e))
        except Exception as e:
            self.show_error(f"Unexpected error: {str(e)}")
    
    def display_result(self, num1: float, num2: float, operation: str, result: float) -> None:
        """Display calculation result in the result label."""
        symbol = self.calculator.get_operation_symbol(operation)
        
        # Format numbers for display
        num1_str = self.calculator.format_number(num1)
        num2_str = self.calculator.format_number(num2)
        result_str = self.calculator.format_number(result)
        
        result_text = f"{num1_str} {symbol} {num2_str} = {result_str}"
        self.result_var.set(result_text)
    
    def add_to_history(self, num1: float, num2: float, operation: str, result: float) -> None:
        """Add calculation to history listbox."""
        symbol = self.calculator.get_operation_symbol(operation)
        num1_str = self.calculator.format_number(num1)
        num2_str = self.calculator.format_number(num2)
        result_str = self.calculator.format_number(result)
        
        history_entry = f"{num1_str} {symbol} {num2_str} = {result_str}"
        
        # Add to top of list
        self.history_listbox.insert(0, history_entry)
        
        # Limit history to 100 items
        if self.history_listbox.size() > 100:
            self.history_listbox.delete(100, tk.END)
    
    def clear_inputs(self) -> None:
        """Clear all input fields and reset to default state."""
        self.num1_entry.delete(0, tk.END)
        self.num2_entry.delete(0, tk.END)
        self.operation_var.set("add")
        self.result_var.set("Enter numbers and select operation")
        self.num1_entry.focus()
    
    def clear_history(self) -> None:
        """Clear all calculation history."""
        self.history_listbox.delete(0, tk.END)
    
    def show_error(self, message: str) -> None:
        """Display error message in result area and show popup."""
        self.result_var.set(f"Error: {message}")
        messagebox.showerror("Calculation Error", message)
    
    # Fullscreen management methods
    def toggle_fullscreen(self, event=None) -> None:
        """Toggle between fullscreen and windowed mode."""
        if not self.is_main_window:
            return
        
        self.is_fullscreen = not self.is_fullscreen
        
        if self.is_fullscreen:
            self.make_fullscreen()
        else:
            self.make_windowed()
    
    def make_fullscreen(self) -> None:
        """Switch to fullscreen mode with cross-platform compatibility."""
        try:
            self.parent.state('zoomed')  # Windows
        except tk.TclError:
            try:
                self.parent.attributes('-zoomed', True)  # Linux
            except tk.TclError:
                # Fallback: manual fullscreen
                screen_width = self.parent.winfo_screenwidth()
                screen_height = self.parent.winfo_screenheight()
                self.parent.geometry(f"{screen_width}x{screen_height}+0+0")
        
        self.parent.resizable(True, True)
    
    def make_windowed(self) -> None:
        """Switch to windowed mode."""
        try:
            self.parent.state('normal')
        except tk.TclError:
            try:
                self.parent.attributes('-zoomed', False)
            except tk.TclError:
                pass
        
        # Set windowed size and center
        width = self.config['width']
        height = self.config['height']
        self.parent.geometry(f"{width}x{height}")
        self.center_window()
        
        self.parent.resizable(self.config['resizable'], self.config['resizable'])
    
    def center_window(self) -> None:
        """Center the window on the screen."""
        self.parent.update_idletasks()
        
        # Get dimensions
        window_width = self.parent.winfo_reqwidth()
        window_height = self.parent.winfo_reqheight()
        screen_width = self.parent.winfo_screenwidth()
        screen_height = self.parent.winfo_screenheight()
        
        # Calculate center position
        x = (screen_width - window_width) // 2
        y = (screen_height - window_height) // 2
        
        self.parent.geometry(f"+{x}+{y}")