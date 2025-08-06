"""
main.py - Demo and Usage Examples

This file demonstrates how to use the shopping cart system with practical examples.
Run this file to see the cart system in action with various scenarios.
"""

from item import Item
from shopping_cart import ShoppingCart
from discount import PercentageDiscount, FixedAmountDiscount, CategoryDiscount
from cart_manager import CartManager, create_sample_items


def demo_basic_operations():
    """Demonstrate basic cart operations."""
    print("🛒 BASIC CART OPERATIONS DEMO")
    print("=" * 50)
    
    # Create a cart
    cart = ShoppingCart()
    
    # Create some items
    laptop = Item("Gaming Laptop", 1299.99, "electronics")
    mouse = Item("Wireless Mouse", 45.99, "electronics")
    shirt = Item("Cotton T-Shirt", 24.99, "clothing")
    
    # Add items
    cart.add_item(laptop, 1)
    cart.add_item(mouse, 2)
    cart.add_item(shirt, 3)
    
    print(f"Items in cart: {len(cart)}")
    print(f"Total quantity: {cart.get_total_items()}")
    print(f"Subtotal: ${cart.calculate_subtotal():.2f}")
    
    # Remove an item
    cart.remove_item(mouse, 1)
    print(f"\nAfter removing 1 mouse:")
    print(f"Mouse quantity: {cart.get_quantity(mouse)}")
    
    # Update quantity
    cart.update_quantity(shirt, 5)
    print(f"\nAfter updating shirt quantity to 5:")
    print(f"Shirt quantity: {cart.get_quantity(shirt)}")
    
    print("\n" + str(cart))


def demo_discount_system():
    """Demonstrate the discount system."""
    print("\n\n💰 DISCOUNT SYSTEM DEMO")
    print("=" * 50)
    
    cart = ShoppingCart()
    
    # Add items from different categories
    items = [
        Item("iPhone", 999.99, "electronics"),
        Item("AirPods", 179.99, "electronics"),
        Item("Jacket", 89.99, "clothing"),
        Item("Shoes", 129.99, "clothing")
    ]
    
    for item in items:
        cart.add_item(item, 1)
    
    print("Cart before discounts:")
    print(f"Subtotal: ${cart.calculate_subtotal():.2f}")
    
    # Apply percentage discount
    percent_discount = PercentageDiscount("Summer Sale", 15)
    cart.add_discount(percent_discount)
    
    # Apply category discount
    electronics_discount = CategoryDiscount("Electronics Sale", "electronics", 10)
    cart.add_discount(electronics_discount)
    
    # Apply fixed discount
    fixed_discount = FixedAmountDiscount("Loyalty Bonus", 25.00)
    cart.add_discount(fixed_discount)
    
    summary = cart.get_cart_summary()
    print(f"\nAfter applying discounts:")
    print(f"Subtotal: ${summary['subtotal']:.2f}")
    print(f"Total discount: ${summary['discount']:.2f}")
    print(f"Final total: ${summary['total']:.2f}")
    print(f"Savings: {summary['savings_percentage']:.1f}%")
    
    print("\nApplied discounts:")
    for discount in cart.get_discounts():
        print(f"  • {discount}")


def demo_cart_manager():
    """Demonstrate the CartManager functionality."""
    print("\n\n🛠️ CART MANAGER DEMO")
    print("=" * 50)
    
    manager = CartManager()
    sample_items = create_sample_items()
    
    # Add multiple items at once
    items_to_add = [
        (sample_items[0], 1),  # Laptop
        (sample_items[1], 2),  # 2 Mice
        (sample_items[6], 1)   # Headphones
    ]
    
    errors = manager.add_items_bulk(items_to_add)
    if errors:
        print("Errors:", errors)
    else:
        print("✅ Items added successfully")
    
    # Apply discount by code
    if manager.apply_discount_by_code("ELECTRONICS15"):
        print("✅ Electronics discount applied")
    
    # Show available discounts
    print("\nAvailable discount codes:")
    for code, desc in manager.get_available_discount_codes().items():
        print(f"  {code}: {desc}")
    
    # Show category breakdown
    print("\nCategory totals:")
    for category, data in manager.get_category_totals().items():
        print(f"  {category}: ${data['total']:.2f} ({data['item_count']} items)")
    
    # Show most expensive item
    expensive_item = manager.get_most_expensive_item()
    if expensive_item:
        item, quantity = expensive_item
        print(f"\nMost expensive item: {item.name} (${item.price:.2f})")
    
    # Validate cart
    warnings = manager.validate_cart()
    if warnings:
        print(f"\n⚠️  Cart warnings:")
        for warning in warnings:
            print(f"  • {warning}")
    
    # Show formatted receipt
    print("\n" + manager.format_receipt())


def demo_advanced_features():
    """Demonstrate advanced features."""
    print("\n\n🚀 ADVANCED FEATURES DEMO")
    print("=" * 50)
    
    manager = CartManager()
    items = create_sample_items()
    
    # Add various items
    manager.cart.add_item(items[0], 1)  # Laptop
    manager.cart.add_item(items[2], 2)  # T-shirts
    manager.cart.add_item(items[3], 1)  # Jeans
    manager.cart.add_item(items[4], 3)  # Coffee mugs
    
    # Search functionality
    search_results = manager.search_items_by_name("shirt")
    print(f"Search results for 'shirt': {len(search_results)} items found")
    for item, quantity in search_results:
        print(f"  • {item.name} x{quantity}")
    
    # Category grouping
    print("\nItems by category:")
    for category, items_list in manager.cart.get_items_by_category().items():
        print(f"  {category.title()}:")
        for item, quantity in items_list:
            print(f"    • {item.name} x{quantity}")
    
    # Export cart data
    cart_data = manager.export_cart_data()
    print(f"\nCart export contains {len(cart_data['items'])} items")
    print(f"Cart summary: ${cart_data['summary']['total']:.2f}")


def interactive_demo():
    """Run an interactive demo where user can try different operations."""
    print("\n\n🎮 INTERACTIVE DEMO")
    print("=" * 50)
    print("This would be an interactive session where users can:")
    print("• Add/remove items")
    print("• Apply discount codes")
    print("• View cart contents")
    print("• Calculate totals")
    print("\n(Interactive functionality would be implemented in a CLI interface)")


def main():
    """Run all demonstrations."""
    print("🛍️  SHOPPING CART SYSTEM DEMONSTRATION")
    print("=" * 60)
    
    try:
        demo_basic_operations()
        demo_discount_system()
        demo_cart_manager()
        demo_advanced_features()
        interactive_demo()
        
        print("\n✅ All demonstrations completed successfully!")
        print("Check out the individual files to understand each component.")
        
    except Exception as e:
        print(f"❌ Error during demonstration: {str(e)}")


if __name__ == "__main__":
    main()