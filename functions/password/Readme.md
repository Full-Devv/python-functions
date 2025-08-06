# Password Manager

A clean, modular password generation and validation tool with both GUI and CLI interfaces.

## Features

### 🔐 Password Generation
- Customizable length (4-64 characters)
- Multiple character sets: lowercase, uppercase, digits, special characters
- Option to exclude ambiguous characters (0, O, l, I, 1)
- Guaranteed inclusion of at least one character from each selected type
- Secure randomization with proper shuffling

### ✅ Password Validation
- Comprehensive strength assessment (8-point scoring system)
- Customizable validation criteria
- Real-time feedback on password requirements
- Detailed breakdown of criteria compliance
- Strength ratings: Very Weak, Weak, Medium, Strong, Very Strong

### 🖥️ Dual Interface
- **GUI Mode**: User-friendly tabbed interface with copy-to-clipboard
- **CLI Mode**: Interactive command-line interface
- **Quick Commands**: Single-command generation and validation

## Installation

### Prerequisites
- Python 3.7 or higher
- tkinter (usually included with Python)
- pyperclip (for clipboard functionality)

### Setup
1. Clone or download the repository
2. Install dependencies:
```bash
pip install pyperclip
```

3. Run the application:
```bash
python main.py
```

## Usage

### GUI Mode (Default)
Launch the graphical interface with tabs for generation and validation:
```bash
python main.py
# or
python main.py --gui
```

**Generator Tab:**
- Set password length and character type preferences
- Click "Generate Password" to create a new password
- View password strength automatically
- Copy to clipboard or clear results

**Validator Tab:**
- Enter password to validate
- Configure validation requirements
- View detailed compliance breakdown
- See overall validity and strength score

### CLI Mode
Run the interactive command-line interface:
```bash
python main.py --cli
```

Follow the menu prompts to:
1. Generate passwords with custom settings
2. Validate passwords against criteria
3. Exit the application

### Quick Commands

**Generate Password:**
```bash
# Generate 12-character password (default)
python main.py --generate

# Generate password with specific length
python main.py --generate 16
```

**Validate Password:**
```bash
# Validate with prompt
python main.py --validate

# Validate specific password
python main.py --validate "MyPassword123!"
```

**Help:**
```bash
python main.py --help
```

## Project Structure

```
password-manager/
├── main.py                 # Application entry point & CLI
├── password_generator.py   # Core password generation logic
├── password_validator.py   # Validation & strength assessment
├── password_gui.py         # Tkinter GUI interface
└── README.md              # This file
```

### Module Overview

| Module | Purpose | Dependencies |
|--------|---------|--------------|
| `password_generator.py` | Core generation logic | `random`, `string` |
| `password_validator.py` | Validation & strength scoring | `re`, `typing` |
| `password_gui.py` | Graphical user interface | `tkinter`, `pyperclip` |
| `main.py` | Entry point & CLI interface | All above modules |

## API Reference

### PasswordGenerator

```python
from password_generator import PasswordGenerator

# Generate password with default settings
password = PasswordGenerator.generate()

# Custom generation
password = PasswordGenerator.generate(
    length=16,
    include_lowercase=True,
    include_uppercase=True,
    include_digits=True,
    include_special=True,
    exclude_ambiguous=False
)
```

### PasswordValidator

```python
from password_validator import PasswordValidator

# Validate password
is_valid, criteria = PasswordValidator.validate("MyPassword123!")

# Get strength assessment
strength, score = PasswordValidator.get_strength("MyPassword123!")

# Custom validation criteria
is_valid, criteria = PasswordValidator.validate(
    "password",
    min_length=8,
    require_lowercase=True,
    require_uppercase=True,
    require_digits=True,
    require_special=True,
    max_length=128
)
```

## Configuration

### Default Settings

**Password Generation:**
- Length: 12 characters
- Include lowercase: ✅
- Include uppercase: ✅
- Include digits: ✅
- Include special characters: ✅
- Exclude ambiguous: ❌

**Password Validation:**
- Minimum length: 8 characters
- Maximum length: 128 characters
- Require lowercase: ✅
- Require uppercase: ✅
- Require digits: ✅
- Require special characters: ✅
- No whitespace: ✅ (always enforced)

### Character Sets

| Type | Characters |
|------|------------|
| Lowercase | `a-z` |
| Uppercase | `A-Z` |
| Digits | `0-9` |
| Special | `!@#$%^&*()_+-=[]{}|;:,.<>?` |
| Ambiguous | `0`, `O`, `l`, `I`, `1` (excludable) |

## Examples

### Basic Usage
```python
from password_generator import PasswordGenerator
from password_validator import PasswordValidator

# Generate a secure password
password = PasswordGenerator.generate(length=16)
print(f"Generated: {password}")

# Validate it
is_valid, criteria = PasswordValidator.validate(password)
strength, score = PasswordValidator.get_strength(password)

print(f"Valid: {is_valid}")
print(f"Strength: {strength} ({score}/8)")
print(f"Criteria: {criteria}")
```

### Custom Password Policy
```python
# Generate password for system with restrictions
password = PasswordGenerator.generate(
    length=10,
    include_special=False,  # No special chars allowed
    exclude_ambiguous=True  # Avoid confusion
)

# Validate against relaxed criteria
is_valid, criteria = PasswordValidator.validate(
    password,
    min_length=8,
    require_special=False
)
```

## Security Considerations

### ✅ Good Practices Implemented
- **Secure randomization** using Python's `random` module
- **Character guarantees** ensure complexity requirements
- **No password storage** - generated passwords are not saved
- **Input validation** prevents invalid configurations
- **Whitespace detection** prevents hidden characters

### ⚠️ Important Notes
- This tool generates cryptographically secure passwords for general use
- For high-security applications, consider hardware-based random generators
- Always use unique passwords for different accounts
- Store passwords in a reputable password manager
- Never share passwords through insecure channels

## Testing

### Manual Testing
Run the application and test various scenarios:
```bash
# Test GUI functionality
python main.py

# Test CLI operations
python main.py --cli

# Test edge cases
python main.py --generate 4
python main.py --validate "a"
```

### Unit Testing
Each module can be tested independently:
```python
# Test password generation
from password_generator import PasswordGenerator
password = PasswordGenerator.generate(length=20)
assert len(password) == 20

# Test validation
from password_validator import PasswordValidator
is_valid, _ = PasswordValidator.validate("Test123!")
assert is_valid == True
```

## Troubleshooting

### Common Issues

**GUI won't start:**
```bash
# Check tkinter installation
python -c "import tkinter; print('tkinter OK')"

# Fallback to CLI mode
python main.py --cli
```

**Copy to clipboard fails:**
```bash
# Install pyperclip
pip install pyperclip

# On Linux, may need additional packages
sudo apt-get install xclip  # or xsel
```

**Import errors:**
- Ensure all files are in the same directory
- Check Python version (3.7+ required)
- Verify file permissions

### Error Messages

| Error | Cause | Solution |
|-------|-------|----------|
| "Password length must be at least 1" | Invalid length parameter | Use positive integer |
| "At least one character type must be selected" | All character types disabled | Enable at least one type |
| "Password must be a string" | Invalid input type | Pass string to validator |

## Contributing

### Code Style
- Follow PEP 8 guidelines
- Use type hints for function parameters
- Include comprehensive docstrings
- Maintain single responsibility principle

### Adding Features
1. **New character sets**: Modify `PasswordGenerator` constants
2. **Validation rules**: Extend `PasswordValidator` methods
3. **GUI components**: Add to `PasswordManagerGUI` class
4. **CLI options**: Update `main.py` argument handling

## License

This project is open source and available under the MIT License.

## Author

Created as a demonstration of clean, modular Python architecture with practical password security functionality.

---

**Version:** 1.0  
**Python:** 3.7+  
**Last Updated:** August 2025