"""
shopping_cart.py - Shopping Cart System

This file contains the main ShoppingCart class that manages items, quantities,
and discount applications. It provides a complete interface for cart operations
including adding/removing items, calculating totals, and applying discounts.
"""

from typing import Dict, List, Optional, Tuple
from collections import defaultdict
from item import Item
from discount import Discount


class ShoppingCart:
    """
    A shopping cart that manages items and calculates totals with discount support.
    
    The cart stores items with their quantities and can apply multiple discounts.
    It provides methods for all basic cart operations and detailed total calculations.
    """
    
    def __init__(self):
        """Initialize an empty shopping cart."""
        self._items: Dict[Item, int] = {}
        self._discounts: List[Discount] = []
    
    def add_item(self, item: Item, quantity: int = 1) -> None:
        """
        Add an item to the cart with specified quantity.
        
        Args:
            item (Item): The item to add
            quantity (int): Number of items to add (default: 1)
            
        Raises:
            ValueError: If quantity is not positive
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        
        if item in self._items:
            self._items[item] += quantity
        else:
            self._items[item] = quantity
    
    def remove_item(self, item: Item, quantity: Optional[int] = None) -> bool:
        """
        Remove an item from the cart.
        
        Args:
            item (Item): The item to remove
            quantity (Optional[int]): Number to remove (None removes all)
            
        Returns:
            bool: True if item was removed, False if item wasn't in cart
        """
        if item not in self._items:
            return False
        
        if quantity is None or quantity >= self._items[item]:
            del self._items[item]
        else:
            if quantity <= 0:
                raise ValueError("Quantity to remove must be positive")
            self._items[item] -= quantity
        
        return True
    
    def update_quantity(self, item: Item, new_quantity: int) -> bool:
        """
        Update the quantity of an item in the cart.
        
        Args:
            item (Item): The item to update
            new_quantity (int): New quantity (0 removes the item)
            
        Returns:
            bool: True if updated successfully, False if item not in cart
        """
        if item not in self._items:
            return False
        
        if new_quantity <= 0:
            del self._items[item]
        else:
            self._items[item] = new_quantity
        
        return True
    
    def clear(self) -> None:
        """Remove all items from the cart."""
        self._items.clear()
        self._discounts.clear()
    
    def get_quantity(self, item: Item) -> int:
        """Get the quantity of a specific item in the cart."""
        return self._items.get(item, 0)
    
    def get_items(self) -> Dict[Item, int]:
        """Get a copy of all items and their quantities."""
        return self._items.copy()
    
    def get_total_items(self) -> int:
        """Get the total number of individual items in the cart."""
        return sum(self._items.values())
    
    def is_empty(self) -> bool:
        """Check if the cart is empty."""
        return len(self._items) == 0
    
    def add_discount(self, discount: Discount) -> None:
        """Add a discount to be applied to the cart."""
        if discount not in self._discounts:
            self._discounts.append(discount)
    
    def remove_discount(self, discount: Discount) -> bool:
        """
        Remove a discount from the cart.
        
        Returns:
            bool: True if discount was removed, False if not found
        """
        try:
            self._discounts.remove(discount)
            return True
        except ValueError:
            return False
    
    def clear_discounts(self) -> None:
        """Remove all discounts from the cart."""
        self._discounts.clear()
    
    def get_discounts(self) -> List[Discount]:
        """Get a copy of all applied discounts."""
        return self._discounts.copy()
    
    def calculate_subtotal(self) -> float:
        """Calculate the subtotal (before discounts)."""
        return sum(item.price * quantity for item, quantity in self._items.items())
    
    def calculate_discount_amount(self) -> float:
        """Calculate the total discount amount."""
        if not self._discounts:
            return 0.0
        
        subtotal = self.calculate_subtotal()
        total_discount = sum(
            discount.apply(self._items, subtotal) 
            for discount in self._discounts
        )
        
        # Ensure discount doesn't exceed subtotal
        return min(total_discount, subtotal)
    
    def calculate_total(self) -> float:
        """Calculate the final total (subtotal - discounts)."""
        subtotal = self.calculate_subtotal()
        discount_amount = self.calculate_discount_amount()
        return max(0.0, subtotal - discount_amount)
    
    def get_cart_summary(self) -> Dict[str, float]:
        """
        Get a summary of cart totals.
        
        Returns:
            Dict with keys: 'subtotal', 'discount', 'total', 'savings_percentage'
        """
        subtotal = self.calculate_subtotal()
        discount_amount = self.calculate_discount_amount()
        total = self.calculate_total()
        savings_percentage = (discount_amount / subtotal * 100) if subtotal > 0 else 0
        
        return {
            'subtotal': subtotal,
            'discount': discount_amount,
            'total': total,
            'savings_percentage': savings_percentage
        }
    
    def get_items_by_category(self) -> Dict[str, List[Tuple[Item, int]]]:
        """Group cart items by category."""
        categories = defaultdict(list)
        for item, quantity in self._items.items():
            categories[item.category].append((item, quantity))
        return dict(categories)
    
    def __len__(self) -> int:
        """Return the number of unique items in the cart."""
        return len(self._items)
    
    def __str__(self) -> str:
        """String representation of the cart."""
        if self.is_empty():
            return "Empty cart"
        
        lines = ["Shopping Cart:"]
        for item, quantity in self._items.items():
            lines.append(f"  {item} x{quantity} = ${item.price * quantity:.2f}")
        
        summary = self.get_cart_summary()
        lines.extend([
            f"Subtotal: ${summary['subtotal']:.2f}",
            f"Discount: -${summary['discount']:.2f}",
            f"Total: ${summary['total']:.2f}"
        ])
        
        return "\n".join(lines)