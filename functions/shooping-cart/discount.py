"""
discount.py - Discount System

This file contains the discount system that handles various types of discounts
that can be applied to a shopping cart. It supports percentage discounts,
fixed amount discounts, and category-specific discounts.
"""

from abc import ABC, abstractmethod
from typing import Dict, List
from item import Item


class Discount(ABC):
    """Abstract base class for all discount types."""
    
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
    
    @abstractmethod
    def apply(self, items: Dict[Item, int], subtotal: float) -> float:
        """Apply the discount and return the discount amount."""
        pass
    
    def __str__(self) -> str:
        return f"{self.name}: {self.description}"


class PercentageDiscount(Discount):
    """Applies a percentage discount to the total."""
    
    def __init__(self, name: str, percentage: float, description: str = ""):
        if not (0 <= percentage <= 100):
            raise ValueError("Percentage must be between 0 and 100")
        
        self.percentage = percentage
        desc = description or f"{percentage}% off total"
        super().__init__(name, desc)
    
    def apply(self, items: Dict[Item, int], subtotal: float) -> float:
        return subtotal * (self.percentage / 100)


class FixedAmountDiscount(Discount):
    """Applies a fixed dollar amount discount."""
    
    def __init__(self, name: str, amount: float, description: str = ""):
        if amount < 0:
            raise ValueError("Discount amount cannot be negative")
        
        self.amount = amount
        desc = description or f"${amount:.2f} off"
        super().__init__(name, desc)
    
    def apply(self, items: Dict[Item, int], subtotal: float) -> float:
        return min(self.amount, subtotal)  # Don't discount more than the subtotal


class CategoryDiscount(Discount):
    """Applies a percentage discount to specific categories."""
    
    def __init__(self, name: str, category: str, percentage: float, description: str = ""):
        if not (0 <= percentage <= 100):
            raise ValueError("Percentage must be between 0 and 100")
        
        self.category = category.lower()
        self.percentage = percentage
        desc = description or f"{percentage}% off {category} items"
        super().__init__(name, desc)
    
    def apply(self, items: Dict[Item, int], subtotal: float) -> float:
        category_total = sum(
            item.price * quantity 
            for item, quantity in items.items() 
            if item.category.lower() == self.category
        )
        return category_total * (self.percentage / 100)


class MinimumPurchaseDiscount(Discount):
    """Applies discount only if minimum purchase amount is met."""
    
    def __init__(self, name: str, min_amount: float, discount: Discount):
        self.min_amount = min_amount
        self.base_discount = discount
        super().__init__(
            name, 
            f"{discount.description} (minimum purchase: ${min_amount:.2f})"
        )
    
    def apply(self, items: Dict[Item, int], subtotal: float) -> float:
        if subtotal >= self.min_amount:
            return self.base_discount.apply(items, subtotal)
        return 0.0


# Pre-defined common discounts
COMMON_DISCOUNTS = {
    "WELCOME10": PercentageDiscount("Welcome Discount", 10, "10% off for new customers"),
    "SAVE20": FixedAmountDiscount("Fixed Discount", 20.00, "$20 off your purchase"),
    "ELECTRONICS15": CategoryDiscount("Electronics Sale", "electronics", 15),
    "BIGSPENDER": MinimumPurchaseDiscount(
        "Big Spender Bonus", 
        100.00, 
        PercentageDiscount("VIP Discount", 15)
    )
}