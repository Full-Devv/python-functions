# Advanced Python Calculator

A clean, modular calculator application built with Python and tkinter, demonstrating professional software architecture and clean coding principles.

## 🎯 Project Overview

This calculator project showcases **separation of concerns** and **clean architecture** by splitting functionality into three distinct modules:
- **Business Logic** (pure calculations)
- **User Interface** (GUI interactions)
- **Application Orchestration** (connecting components)

## 📁 Project Structure

```
calculator-project/
├── calculator_logic.py    # Pure business logic
├── calculator_gui.py      # User interface layer
├── main.py               # Application entry point
└── README.md            # This file
```

## 🏗️ Architecture & Design

### File Responsibilities

#### 1. `calculator_logic.py` - Business Logic Layer
**Purpose:** Contains pure mathematical operations with no UI dependencies

**Key Features:**
- ✅ Basic operations: Add, Subtract, Multiply, Divide, Power
- ✅ Input validation and error handling
- ✅ Number formatting utilities
- ✅ Zero division protection
- ✅ Reusable across different interfaces (GUI, CLI, web)

**Example:**
```python
calculator = Calculator()
result = calculator.calculate('add', 10, 5)  # Returns 15
```

#### 2. `calculator_gui.py` - User Interface Layer
**Purpose:** Handles all user interactions and visual presentation

**Key Features:**
- ✅ Clean, responsive tkinter interface
- ✅ Fullscreen/windowed mode toggle
- ✅ Calculation history (up to 100 entries)
- ✅ Real-time input validation
- ✅ Comprehensive keyboard shortcuts
- ✅ Cross-platform compatibility

#### 3. `main.py` - Application Orchestrator
**Purpose:** Connects components and manages application lifecycle

**Key Features:**
- ✅ Configuration management
- ✅ Multiple calculator windows
- ✅ Built-in help system
- ✅ Command-line argument support
- ✅ Proper error handling and shutdown

## 🚀 Getting Started

### Prerequisites
- Python 3.7+
- tkinter (usually included with Python)

### Installation
1. Clone or download the project files
2. Ensure all three Python files are in the same directory
3. Run the application

### Basic Usage
```bash
# Start the calculator
python main.py

# Start in windowed mode
python main.py --windowed

# Use different theme
python main.py --theme vista
```

## ⌨️ Keyboard Shortcuts

### Calculation Controls
| Shortcut | Action |
|----------|--------|
| `Enter` / `Numpad Enter` | Calculate result |
| `Ctrl+C` | Clear all inputs |
| `Ctrl+H` | Clear calculation history |

### Window Controls
| Shortcut | Action |
|----------|--------|
| `Esc` / `F11` | Toggle fullscreen mode |
| `Alt+Enter` | Alternative fullscreen toggle |
| `Ctrl+N` | Open new calculator window |
| `Ctrl+Q` | Quit application |

### Help & Navigation
| Shortcut | Action |
|----------|--------|
| `F1` | Show help dialog |
| `Tab` | Navigate between input fields |

## 🔧 Operations Supported

| Operation | Symbol | Description |
|-----------|--------|-------------|
| Add | + | Addition of two numbers |
| Subtract | − | Subtraction of second from first |
| Multiply | × | Multiplication of two numbers |
| Divide | ÷ | Division with zero-division protection |
| Power | ^ | Exponentiation (a^b) |

## 🎨 Features

### User Experience
- **Fullscreen Mode:** Starts in fullscreen, toggle with Esc/F11
- **Input Validation:** Real-time validation with clear error messages
- **History Tracking:** Automatic calculation history with scrollable list
- **Number Formatting:** Intelligent display formatting (removes unnecessary decimals)
- **Focus Management:** Smart tab navigation and focus handling

### Technical Features
- **Cross-Platform:** Works on Windows, Linux, and macOS
- **Multiple Windows:** Open multiple calculator instances
- **Configurable:** Theme and size customization
- **Error Handling:** Comprehensive error handling with user-friendly messages
- **Memory Efficient:** History limited to prevent memory bloat

## 🧩 Clean Coding Principles

### 1. Separation of Concerns
```python
# Logic layer - no UI dependencies
class Calculator:
    @staticmethod
    def add(a: float, b: float) -> float:
        return a + b

# UI layer - delegates calculations
class CalculatorGUI:
    def perform_calculation(self):
        result = self.calculator.calculate(operation, num1, num2)
```

### 2. Dependency Injection
- GUI receives Calculator instance instead of creating it
- Makes testing and mocking straightforward
- Allows different calculator implementations

### 3. Single Responsibility Principle
- Each class has one clear purpose
- Methods are focused and do one thing well
- Easy to maintain and extend

### 4. Error Handling
- Graceful error handling at all levels
- User-friendly error messages
- No application crashes from invalid input

## 🔧 Extending the Application

### Adding New Operations
1. **Add to Logic Layer:**
```python
# In calculator_logic.py
@staticmethod
def modulo(a: float, b: float) -> float:
    """Calculate modulo operation."""
    if b == 0:
        raise ZeroDivisionError("Cannot calculate modulo by zero")
    return a % b

# Update get_available_operations method
def get_available_operations(cls):
    return {
        'add': cls.add,
        'subtract': cls.subtract,
        'multiply': cls.multiply,
        'divide': cls.divide,
        'power': cls.power,
        'modulo': cls.modulo  # Add new operation
    }
```

2. **Update Symbol Mapping:**
```python
# In get_operation_symbol method
symbols = {
    'add': '+',
    'subtract': '−',
    'multiply': '×',
    'divide': '÷',
    'power': '^',
    'modulo': '%'  # Add new symbol
}
```

### Customizing the Interface
- Modify `calculator_gui.py` for UI changes
- Update configuration in `main.py` for different defaults
- Add new themes by changing the `theme` parameter

### Creating Different Interfaces
The `Calculator` class can be used with any interface:
```python
# Command line interface
from calculator_logic import Calculator

calc = Calculator()
result = calc.calculate('multiply', 6, 7)
print(f"6 × 7 = {result}")

# Web interface (with Flask/Django)
# Mobile app interface
# API endpoint
```

## 🧪 Testing

The modular design makes testing straightforward:

```python
# Unit test example
import unittest
from calculator_logic import Calculator

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()
    
    def test_addition(self):
        result = self.calc.add(5, 3)
        self.assertEqual(result, 8)
    
    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            self.calc.divide(10, 0)
```

## 🔍 Troubleshooting

### Common Issues

**Application won't start:**
- Ensure Python 3.7+ is installed
- Check that tkinter is available: `python -c "import tkinter"`

**Fullscreen not working:**
- Try different fullscreen shortcuts (Esc, F11, Alt+Enter)
- Some window managers may override these shortcuts

**Theme not applying:**
- Check available themes: `python -c "import tkinter.ttk; print(tkinter.ttk.Style().theme_names())"`
- Use `--theme` with a valid theme name

## 📋 Command Line Options

| Option | Description | Example |
|--------|-------------|---------|
| `--windowed` | Start in windowed mode instead of fullscreen | `python main.py --windowed` |
| `--theme THEME` | Set the UI theme | `python main.py --theme vista` |

## 🎯 Learning Objectives

This project demonstrates:
- **Clean Architecture:** Proper separation of concerns
- **Modular Design:** Independent, reusable components
- **Error Handling:** Robust error management
- **User Experience:** Professional UI/UX design
- **Code Organization:** Maintainable code structure
- **Documentation:** Comprehensive code documentation

## 🤝 Contributing

To contribute to this project:
1. Follow the existing code structure
2. Maintain separation of concerns
3. Add proper documentation and type hints
4. Test your changes thoroughly
5. Update this README if adding new features

## 📄 License

This project is created for educational purposes and demonstrates clean coding principles in Python GUI development.

---

**Built with ❤️ using Python and tkinter**

*Demonstrating that clean code and good architecture make software maintainable, testable, and professional.*