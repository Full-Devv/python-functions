"""
item.py - Item Model

This file defines the Item class that represents a product in the shopping cart.
It encapsulates item properties like name, price, and category, providing a clean
interface for working with individual items.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Item:
    """
    Represents an item that can be added to a shopping cart.
    
    Attributes:
        name (str): The name of the item
        price (float): The price of the item
        category (str): The category the item belongs to (e.g., 'electronics', 'clothing')
        description (Optional[str]): Optional description of the item
    """
    name: str
    price: float
    category: str = "general"
    description: Optional[str] = None
    
    def __post_init__(self):
        """Validate item data after initialization."""
        if self.price < 0:
            raise ValueError("Price cannot be negative")
        if not self.name.strip():
            raise ValueError("Item name cannot be empty")
    
    def __str__(self) -> str:
        """String representation of the item."""
        return f"{self.name} - ${self.price:.2f}"
    
    def __repr__(self) -> str:
        """Developer-friendly representation of the item."""
        return f"Item(name='{self.name}', price={self.price}, category='{self.category}')"