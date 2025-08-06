import tkinter as tk
from tkinter import ttk, messagebox
import pyperclip
from pwdgenerator import PasswordGenerator
from pwdvalidator import PasswordValidator


class PasswordManagerGUI:
    """GUI for password generation and validation."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Password Manager")
        self.root.geometry("600x700")
        self.root.resizable(True, True)
        
        self.setup_gui()
    
    def setup_gui(self):
        """Initialize the GUI components."""
        # Create notebook for tabs
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Generator tab
        self.generator_frame = ttk.Frame(notebook)
        notebook.add(self.generator_frame, text="Generator")
        self.setup_generator_tab()
        
        # Validator tab
        self.validator_frame = ttk.Frame(notebook)
        notebook.add(self.validator_frame, text="Validator")
        self.setup_validator_tab()
    
    def setup_generator_tab(self):
        """Setup the password generator tab."""
        # Generator options frame
        options_frame = ttk.LabelFrame(self.generator_frame, text="Options", padding=10)
        options_frame.pack(fill='x', padx=10, pady=5)
        
        # Length
        length_frame = ttk.Frame(options_frame)
        length_frame.pack(fill='x', pady=2)
        ttk.Label(length_frame, text="Length:").pack(side='left')
        self.length_var = tk.IntVar(value=12)
        length_spin = ttk.Spinbox(length_frame, from_=4, to=64, textvariable=self.length_var, width=10)
        length_spin.pack(side='right')
        
        # Character type checkboxes
        self.lowercase_var = tk.BooleanVar(value=True)
        self.uppercase_var = tk.BooleanVar(value=True)
        self.digits_var = tk.BooleanVar(value=True)
        self.special_var = tk.BooleanVar(value=True)
        self.exclude_ambiguous_var = tk.BooleanVar(value=False)
        
        ttk.Checkbutton(options_frame, text="Include lowercase letters", variable=self.lowercase_var).pack(anchor='w', pady=1)
        ttk.Checkbutton(options_frame, text="Include uppercase letters", variable=self.uppercase_var).pack(anchor='w', pady=1)
        ttk.Checkbutton(options_frame, text="Include digits", variable=self.digits_var).pack(anchor='w', pady=1)
        ttk.Checkbutton(options_frame, text="Include special characters", variable=self.special_var).pack(anchor='w', pady=1)
        ttk.Checkbutton(options_frame, text="Exclude ambiguous characters", variable=self.exclude_ambiguous_var).pack(anchor='w', pady=1)
        
        # Generate button
        generate_btn = ttk.Button(options_frame, text="Generate Password", command=self.generate_password)
        generate_btn.pack(pady=10)
        
        # Result frame
        result_frame = ttk.LabelFrame(self.generator_frame, text="Generated Password", padding=10)
        result_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Password display
        self.password_text = tk.Text(result_frame, height=3, wrap='word', font=('Courier', 12))
        self.password_text.pack(fill='both', expand=True, pady=(0, 10))
        
        # Action buttons
        button_frame = ttk.Frame(result_frame)
        button_frame.pack(fill='x')
        
        ttk.Button(button_frame, text="Copy to Clipboard", command=self.copy_password).pack(side='left', padx=(0, 10))
        ttk.Button(button_frame, text="Clear", command=self.clear_password).pack(side='left')
    
    def setup_validator_tab(self):
        """Setup the password validator tab."""
        # Input frame
        input_frame = ttk.LabelFrame(self.validator_frame, text="Password to Validate", padding=10)
        input_frame.pack(fill='x', padx=10, pady=5)
        
        self.validate_entry = tk.Text(input_frame, height=3, wrap='word', font=('Courier', 12))
        self.validate_entry.pack(fill='both', expand=True, pady=(0, 10))
        
        # Validation options
        options_frame = ttk.LabelFrame(self.validator_frame, text="Validation Criteria", padding=10)
        options_frame.pack(fill='x', padx=10, pady=5)
        
        # Min length
        length_frame = ttk.Frame(options_frame)
        length_frame.pack(fill='x', pady=2)
        ttk.Label(length_frame, text="Minimum Length:").pack(side='left')
        self.min_length_var = tk.IntVar(value=8)
        ttk.Spinbox(length_frame, from_=1, to=32, textvariable=self.min_length_var, width=10).pack(side='right')
        
        # Requirements
        self.req_lowercase_var = tk.BooleanVar(value=True)
        self.req_uppercase_var = tk.BooleanVar(value=True)
        self.req_digits_var = tk.BooleanVar(value=True)
        self.req_special_var = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(options_frame, text="Require lowercase letters", variable=self.req_lowercase_var).pack(anchor='w', pady=1)
        ttk.Checkbutton(options_frame, text="Require uppercase letters", variable=self.req_uppercase_var).pack(anchor='w', pady=1)
        ttk.Checkbutton(options_frame, text="Require digits", variable=self.req_digits_var).pack(anchor='w', pady=1)
        ttk.Checkbutton(options_frame, text="Require special characters", variable=self.req_special_var).pack(anchor='w', pady=1)
        
        # Validate button
        ttk.Button(options_frame, text="Validate Password", command=self.validate_password).pack(pady=10)
        
        # Results frame
        results_frame = ttk.LabelFrame(self.validator_frame, text="Validation Results", padding=10)
        results_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        self.results_text = tk.Text(results_frame, height=10, wrap='word', font=('Consolas', 10))
        self.results_text.pack(fill='both', expand=True)
    
    def generate_password(self):
        """Generate a password with current settings."""
        try:
            password = PasswordGenerator.generate(
                length=self.length_var.get(),
                include_lowercase=self.lowercase_var.get(),
                include_uppercase=self.uppercase_var.get(),
                include_digits=self.digits_var.get(),
                include_special=self.special_var.get(),
                exclude_ambiguous=self.exclude_ambiguous_var.get()
            )
            
            self.password_text.delete('1.0', tk.END)
            self.password_text.insert('1.0', password)
            
            # Show strength
            strength, score = PasswordValidator.get_strength(password)
            self.password_text.insert(tk.END, f"\n\nStrength: {strength} ({score}/8)")
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
    
    def copy_password(self):
        """Copy password to clipboard."""
        password_content = self.password_text.get('1.0', tk.END).strip()
        if password_content:
            # Extract just the password (first line)
            password = password_content.split('\n')[0]
            try:
                pyperclip.copy(password)
                messagebox.showinfo("Success", "Password copied to clipboard!")
            except Exception:
                messagebox.showwarning("Warning", "Could not copy to clipboard. Please copy manually.")
    
    def clear_password(self):
        """Clear the password display."""
        self.password_text.delete('1.0', tk.END)
    
    def validate_password(self):
        """Validate the entered password."""
        password = self.validate_entry.get('1.0', tk.END).strip()
        
        if not password:
            messagebox.showwarning("Warning", "Please enter a password to validate.")
            return
        
        try:
            # Perform validation
            is_valid, criteria = PasswordValidator.validate(
                password,
                min_length=self.min_length_var.get(),
                require_lowercase=self.req_lowercase_var.get(),
                require_uppercase=self.req_uppercase_var.get(),
                require_digits=self.req_digits_var.get(),
                require_special=self.req_special_var.get()
            )
            
            # Get strength
            strength, score = PasswordValidator.get_strength(password)
            
            # Display results
            self.results_text.delete('1.0', tk.END)
            
            result_text = f"PASSWORD VALIDATION RESULTS\n"
            result_text += f"{'='*40}\n\n"
            result_text += f"Password: {password}\n"
            result_text += f"Length: {len(password)} characters\n\n"
            result_text += f"Overall Valid: {'✓ YES' if is_valid else '✗ NO'}\n"
            result_text += f"Strength: {strength} (Score: {score}/8)\n\n"
            result_text += f"CRITERIA BREAKDOWN:\n"
            result_text += f"{'-'*20}\n"
            
            for criterion, passed in criteria.items():
                status = "✓ PASS" if passed else "✗ FAIL"
                readable_name = self._get_readable_criterion_name(criterion)
                result_text += f"{readable_name}: {status}\n"
            
            self.results_text.insert('1.0', result_text)
            
        except Exception as e:
            messagebox.showerror("Error", f"Validation failed: {str(e)}")
    
    def _get_readable_criterion_name(self, criterion):
        """Convert criterion keys to readable names."""
        names = {
            'length_ok': 'Length requirement',
            'has_lowercase': 'Lowercase letters',
            'has_uppercase': 'Uppercase letters', 
            'has_digits': 'Digits',
            'has_special': 'Special characters',
            'no_whitespace': 'No whitespace'
        }
        return names.get(criterion, criterion)


if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordManagerGUI(root)
    root.mainloop()