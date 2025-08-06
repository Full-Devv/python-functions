"""
Calculator Logic Module
Pure business logic for calculator operations.
No UI dependencies - can be used in any interface (GUI, CLI, web, etc.)
"""

from typing import Dict, Callable


class Calculator:
    """
    Core calculator logic with mathematical operations.
    This class contains only pure functions with no side effects.
    """
    
    @staticmethod
    def add(a: float, b: float) -> float:
        """
        Add two numbers.
        
        Args:
            a (float): First number
            b (float): Second number
            
        Returns:
            float: Sum of a and b
        """
        return a + b
    
    @staticmethod
    def subtract(a: float, b: float) -> float:
        """
        Subtract second number from first number.
        
        Args:
            a (float): Number to subtract from
            b (float): Number to subtract
            
        Returns:
            float: Difference of a and b
        """
        return a - b
    
    @staticmethod
    def multiply(a: float, b: float) -> float:
        """
        Multiply two numbers.
        
        Args:
            a (float): First number
            b (float): Second number
            
        Returns:
            float: Product of a and b
        """
        return a * b
    
    @staticmethod
    def divide(a: float, b: float) -> float:
        """
        Divide first number by second number.
        
        Args:
            a (float): Dividend (number to be divided)
            b (float): Divisor (number to divide by)
            
        Returns:
            float: Quotient of a and b
            
        Raises:
            ZeroDivisionError: When attempting to divide by zero
        """
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    
    @staticmethod
    def power(a: float, b: float) -> float:
        """
        Raise first number to the power of second number.
        
        Args:
            a (float): Base number
            b (float): Exponent
            
        Returns:
            float: a raised to the power of b
        """
        return a ** b
    
    @staticmethod
    def is_valid_number(value) -> bool:
        """
        Validate if input is a valid number.
        
        Args:
            value: Value to validate
            
        Returns:
            bool: True if value can be converted to float
        """
        try:
            float(value)
            return True
        except (ValueError, TypeError):
            return False
    
    @classmethod
    def get_available_operations(cls) -> Dict[str, Callable[[float, float], float]]:
        """
        Get dictionary of available operations.
        
        Returns:
            Dict[str, Callable]: Mapping of operation names to functions
        """
        return {
            'add': cls.add,
            'subtract': cls.subtract,
            'multiply': cls.multiply,
            'divide': cls.divide,
            'power': cls.power
        }
    
    @classmethod
    def calculate(cls, operation: str, a: float, b: float) -> float:
        """
        Perform calculation based on operation string.
        
        Args:
            operation (str): Operation name ('add', 'subtract', 'multiply', 'divide', 'power')
            a (float): First number
            b (float): Second number
            
        Returns:
            float: Result of calculation
            
        Raises:
            ValueError: For invalid operation names
            ZeroDivisionError: For division by zero
        """
        operations = cls.get_available_operations()
        
        op = operation.lower().strip()
        if op not in operations:
            valid_ops = ', '.join(operations.keys())
            raise ValueError(f"Invalid operation '{operation}'. Valid operations: {valid_ops}")
        
        return operations[op](a, b)
    
    @staticmethod
    def format_number(num: float) -> str:
        """
        Format number for display by removing unnecessary decimal places.
        
        Args:
            num (float): Number to format
            
        Returns:
            str: Formatted number string
        """
        if num == int(num):
            return str(int(num))
        else:
            return f"{num:.6g}"  # Up to 6 significant digits
    
    @staticmethod
    def get_operation_symbol(operation: str) -> str:
        """
        Get mathematical symbol for operation.
        
        Args:
            operation (str): Operation name
            
        Returns:
            str: Mathematical symbol
        """
        symbols = {
            'add': '+',
            'subtract': '−',
            'multiply': '×',
            'divide': '÷',
            'power': '^'
        }
        return symbols.get(operation.lower(), '?')