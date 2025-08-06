#!/usr/bin/env python3
"""
Password Manager Application
A clean, modular password generation and validation tool.

Modules:
- password_generator: Core password generation logic
- password_validator: Password validation and strength assessment  
- password_gui: Tkinter-based GUI interface
- main: Application entry point and CLI interface
"""

import sys
import tkinter as tk
from pwdgenerator import PasswordGenerator
from pwdvalidator import PasswordValidator
from pwdgui import PasswordManagerGUI


def run_gui():
    """Launch the GUI version of the application."""
    root = tk.Tk()
    app = PasswordManagerGUI(root)
    root.mainloop()


def run_cli():
    """Run a simple command-line interface."""
    print("Password Manager - CLI Mode")
    print("=" * 30)
    
    while True:
        print("\nOptions:")
        print("1. Generate password")
        print("2. Validate password") 
        print("3. Exit")
        
        choice = input("\nSelect option (1-3): ").strip()
        
        if choice == '1':
            generate_password_cli()
        elif choice == '2':
            validate_password_cli()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


def generate_password_cli():
    """CLI password generation."""
    try:
        length = int(input("Password length (default 12): ") or "12")
        
        print("\nInclude character types (y/n):")
        lowercase = input("Lowercase letters (default y): ").lower() != 'n'
        uppercase = input("Uppercase letters (default y): ").lower() != 'n'  
        digits = input("Digits (default y): ").lower() != 'n'
        special = input("Special characters (default y): ").lower() != 'n'
        exclude_ambiguous = input("Exclude ambiguous chars (default n): ").lower() == 'y'
        
        password = PasswordGenerator.generate(
            length=length,
            include_lowercase=lowercase,
            include_uppercase=uppercase,
            include_digits=digits,
            include_special=special,
            exclude_ambiguous=exclude_ambiguous
        )
        
        strength, score = PasswordValidator.get_strength(password)
        
        print(f"\nGenerated Password: {password}")
        print(f"Strength: {strength} (Score: {score}/8)")
        
    except ValueError as e:
        print(f"Error: {e}")
    except KeyboardInterrupt:
        print("\nOperation cancelled.")


def validate_password_cli():
    """CLI password validation."""
    try:
        password = input("Enter password to validate: ")
        
        if not password:
            print("No password entered.")
            return
        
        print("\nValidation criteria (y/n, defaults shown):")
        min_length = int(input("Minimum length (default 8): ") or "8")
        require_lowercase = input("Require lowercase (default y): ").lower() != 'n'
        require_uppercase = input("Require uppercase (default y): ").lower() != 'n'
        require_digits = input("Require digits (default y): ").lower() != 'n'
        require_special = input("Require special chars (default y): ").lower() != 'n'
        
        is_valid, criteria = PasswordValidator.validate(
            password,
            min_length=min_length,
            require_lowercase=require_lowercase,
            require_uppercase=require_uppercase,
            require_digits=require_digits,
            require_special=require_special
        )
        
        strength, score = PasswordValidator.get_strength(password)
        
        print(f"\n{'='*40}")
        print(f"Password: {'*' * len(password)}")  # Hide password
        print(f"Length: {len(password)} characters")
        print(f"Valid: {'✓ YES' if is_valid else '✗ NO'}")
        print(f"Strength: {strength} (Score: {score}/8)")
        
        print(f"\nCriteria breakdown:")
        criterion_names = {
            'length_ok': 'Length requirement',
            'has_lowercase': 'Lowercase letters',
            'has_uppercase': 'Uppercase letters', 
            'has_digits': 'Digits',
            'has_special': 'Special characters',
            'no_whitespace': 'No whitespace'
        }
        
        for criterion, passed in criteria.items():
            name = criterion_names.get(criterion, criterion)
            status = "✓ PASS" if passed else "✗ FAIL"
            print(f"  {name}: {status}")
        
    except ValueError as e:
        print(f"Error: {e}")
    except KeyboardInterrupt:
        print("\nOperation cancelled.")


def show_help():
    """Display help information."""
    help_text = """
Password Manager - Usage

GUI Mode (default):
    python main.py
    python main.py --gui

CLI Mode:
    python main.py --cli

Quick Generation:
    python main.py --generate [length]
    
Quick Validation:
    python main.py --validate "password"

Options:
    --help, -h    Show this help message
    --gui         Launch GUI (default)
    --cli         Run in CLI mode
    --generate    Quick password generation
    --validate    Quick password validation

Examples:
    python main.py --generate 16
    python main.py --validate "MyPassword123!"
    """
    print(help_text)


def main():
    """Main application entry point."""
    args = sys.argv[1:]
    
    if not args or '--gui' in args:
        # Default: Run GUI
        try:
            run_gui()
        except ImportError as e:
            print(f"GUI dependencies not available: {e}")
            print("Falling back to CLI mode...")
            run_cli()
        except Exception as e:
            print(f"GUI failed to start: {e}")
            print("Falling back to CLI mode...")
            run_cli()
            
    elif '--cli' in args:
        run_cli()
        
    elif '--generate' in args:
        try:
            idx = args.index('--generate')
            length = int(args[idx + 1]) if len(args) > idx + 1 else 12
        except (ValueError, IndexError):
            length = 12
        
        password = PasswordGenerator.generate(length=length)
        strength, score = PasswordValidator.get_strength(password)
        print(f"Generated Password: {password}")
        print(f"Strength: {strength} (Score: {score}/8)")
        
    elif '--validate' in args:
        try:
            idx = args.index('--validate')
            password = args[idx + 1] if len(args) > idx + 1 else ""
        except IndexError:
            password = ""
        
        if not password:
            password = input("Enter password to validate: ")
        
        if password:
            is_valid, criteria = PasswordValidator.validate(password)
            strength, score = PasswordValidator.get_strength(password)
            
            print(f"Valid: {'✓ YES' if is_valid else '✗ NO'}")
            print(f"Strength: {strength} (Score: {score}/8)")
        
    elif '--help' in args or '-h' in args:
        show_help()
        
    else:
        print("Unknown arguments. Use --help for usage information.")
        show_help()


if __name__ == "__main__":
    main()