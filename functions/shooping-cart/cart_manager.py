"""
cart_manager.py - Cart Management Utilities

This file provides utility functions and a high-level interface for managing
shopping carts. It includes functions for cart operations, validation,
and formatting output for display.
"""

from typing import List, Dict, Optional, Tuple
from item import Item
from shopping_cart import ShoppingCart
from discount import Discount, COMMON_DISCOUNTS


class CartManager:
    """
    High-level manager for shopping cart operations.
    
    Provides utility methods for common cart operations, validation,
    and formatted output for user interfaces.
    """
    
    def __init__(self):
        self.cart = ShoppingCart()
    
    def add_items_bulk(self, items_with_quantities: List[Tuple[Item, int]]) -> List[str]:
        """
        Add multiple items to the cart at once.
        
        Args:
            items_with_quantities: List of (item, quantity) tuples
            
        Returns:
            List of error messages (empty if all successful)
        """
        errors = []
        for item, quantity in items_with_quantities:
            try:
                self.cart.add_item(item, quantity)
            except ValueError as e:
                errors.append(f"Error adding {item.name}: {str(e)}")
        return errors
    
    def apply_discount_by_code(self, discount_code: str) -> bool:
        """
        Apply a discount using a predefined discount code.
        
        Args:
            discount_code: The discount code to apply
            
        Returns:
            bool: True if discount was applied successfully
        """
        discount_code = discount_code.upper().strip()
        if discount_code in COMMON_DISCOUNTS:
            self.cart.add_discount(COMMON_DISCOUNTS[discount_code])
            return True
        return False
    
    def get_available_discount_codes(self) -> Dict[str, str]:
        """Get all available discount codes and their descriptions."""
        return {code: discount.description for code, discount in COMMON_DISCOUNTS.items()}
    
    def search_items_by_name(self, search_term: str) -> List[Tuple[Item, int]]:
        """
        Search for items in the cart by name (case-insensitive).
        
        Args:
            search_term: Term to search for in item names
            
        Returns:
            List of (item, quantity) tuples matching the search
        """
        search_term = search_term.lower()
        return [
            (item, quantity) 
            for item, quantity in self.cart.get_items().items()
            if search_term in item.name.lower()
        ]
    
    def get_most_expensive_item(self) -> Optional[Tuple[Item, int]]:
        """Get the most expensive item in the cart."""
        items = self.cart.get_items()
        if not items:
            return None
        
        most_expensive = max(items.keys(), key=lambda item: item.price)
        return (most_expensive, items[most_expensive])
    
    def get_category_totals(self) -> Dict[str, Dict[str, float]]:
        """
        Get totals broken down by category.
        
        Returns:
            Dict with category names as keys and totals info as values
        """
        category_data = {}
        items_by_category = self.cart.get_items_by_category()
        
        for category, items in items_by_category.items():
            total = sum(item.price * quantity for item, quantity in items)
            item_count = sum(quantity for _, quantity in items)
            
            category_data[category] = {
                'total': total,
                'item_count': item_count,
                'unique_items': len(items)
            }
        
        return category_data
    
    def validate_cart(self) -> List[str]:
        """
        Validate the cart and return any warnings or issues.
        
        Returns:
            List of validation messages
        """
        warnings = []
        
        if self.cart.is_empty():
            warnings.append("Cart is empty")
            return warnings
        
        # Check for expensive items
        expensive_threshold = 100.0
        for item, quantity in self.cart.get_items().items():
            if item.price > expensive_threshold:
                warnings.append(f"High-value item: {item.name} (${item.price:.2f})")
        
        # Check for large quantities
        large_quantity_threshold = 10
        for item, quantity in self.cart.get_items().items():
            if quantity > large_quantity_threshold:
                warnings.append(f"Large quantity: {quantity}x {item.name}")
        
        # Check total value
        total = self.cart.calculate_total()
        if total > 1000:
            warnings.append(f"High cart total: ${total:.2f}")
        
        return warnings
    
    def format_receipt(self) -> str:
        """Generate a formatted receipt string."""
        if self.cart.is_empty():
            return "No items in cart"
        
        lines = ["=" * 50]
        lines.append("SHOPPING CART RECEIPT")
        lines.append("=" * 50)
        
        # Items section
        for item, quantity in self.cart.get_items().items():
            line_total = item.price * quantity
            lines.append(f"{item.name:<30} {quantity:>3}x ${item.price:>6.2f} = ${line_total:>8.2f}")
        
        lines.append("-" * 50)
        
        # Summary section
        summary = self.cart.get_cart_summary()
        lines.extend([
            f"{'Subtotal:':<42} ${summary['subtotal']:>8.2f}",
            f"{'Discount:':<42} -${summary['discount']:>7.2f}",
            "=" * 50,
            f"{'TOTAL:':<42} ${summary['total']:>8.2f}"
        ])
        
        if summary['savings_percentage'] > 0:
            lines.append(f"You saved {summary['savings_percentage']:.1f}%!")
        
        # Applied discounts
        discounts = self.cart.get_discounts()
        if discounts:
            lines.append("\nApplied Discounts:")
            for discount in discounts:
                lines.append(f"  • {discount}")
        
        lines.append("=" * 50)
        return "\n".join(lines)
    
    def export_cart_data(self) -> Dict:
        """Export cart data as a dictionary for saving/loading."""
        return {
            'items': [
                {
                    'name': item.name,
                    'price': item.price,
                    'category': item.category,
                    'description': item.description,
                    'quantity': quantity
                }
                for item, quantity in self.cart.get_items().items()
            ],
            'discounts': [discount.name for discount in self.cart.get_discounts()],
            'summary': self.cart.get_cart_summary()
        }


# Utility functions for common operations
def create_sample_items() -> List[Item]:
    """Create a list of sample items for testing."""
    return [
        Item("Laptop", 999.99, "electronics", "High-performance laptop"),
        Item("Wireless Mouse", 29.99, "electronics", "Bluetooth wireless mouse"),
        Item("T-Shirt", 19.99, "clothing", "Cotton t-shirt"),
        Item("Jeans", 49.99, "clothing", "Blue denim jeans"),
        Item("Coffee Mug", 12.99, "home", "Ceramic coffee mug"),
        Item("Book", 15.99, "books", "Programming guide"),
        Item("Headphones", 79.99, "electronics", "Noise-canceling headphones")
    ]


def demonstrate_cart_usage():
    """Demonstrate basic cart usage with sample data."""
    manager = CartManager()
    sample_items = create_sample_items()
    
    # Add some items
    manager.cart.add_item(sample_items[0], 1)  # Laptop
    manager.cart.add_item(sample_items[1], 2)  # 2 mice
    manager.cart.add_item(sample_items[2], 3)  # 3 t-shirts
    
    # Apply a discount
    manager.apply_discount_by_code("WELCOME10")
    
    # Print receipt
    print(manager.format_receipt())
    
    return manager