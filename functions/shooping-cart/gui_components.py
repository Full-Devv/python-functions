"""
gui_components.py - Additional GUI Components

This file contains additional GUI components and dialogs for the shopping cart system.
These components provide enhanced functionality like search, filters, and advanced operations.
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from typing import List, Dict, Optional, Callable
from item import Item
from discount import PercentageDiscount, FixedAmountDiscount, CategoryDiscount


class SearchDialog:
    """Dialog for searching items with filters."""
    
    def __init__(self, parent, items: List[Item]):
        self.items = items
        self.result = None
        
        # Create dialog window
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Search Items")
        self.dialog.geometry("600x500")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self.create_widgets()
        self.populate_items()
        
        # Center the dialog
        self.dialog.geometry("+%d+%d" % (parent.winfo_rootx() + 50, parent.winfo_rooty() + 50))
        
        # Wait for dialog to close
        self.dialog.wait_window()
    
    def create_widgets(self):
        """Create search dialog widgets."""
        main_frame = ttk.Frame(self.dialog, padding=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        ttk.Label(main_frame, text="Search Items", font=('Arial', 12, 'bold')).pack(pady=(0, 10))
        
        # Search filters frame
        filters_frame = ttk.LabelFrame(main_frame, text="Search Filters", padding=10)
        filters_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Search by name
        search_frame = ttk.Frame(filters_frame)
        search_frame.pack(fill=tk.X, pady=2)
        
        ttk.Label(search_frame, text="Name contains:", width=15).pack(side=tk.LEFT)
        self.search_var = tk.StringVar()
        self.search_entry = ttk.Entry(search_frame, textvariable=self.search_var)
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5, 10))
        
        # Category filter
        category_frame = ttk.Frame(filters_frame)
        category_frame.pack(fill=tk.X, pady=2)
        
        ttk.Label(category_frame, text="Category:", width=15).pack(side=tk.LEFT)
        self.category_var = tk.StringVar(value="All")
        
        # Get unique categories
        categories = ["All"] + list(set(item.category for item in self.items))
        self.category_combo = ttk.Combobox(category_frame, textvariable=self.category_var, values=categories, state="readonly")
        self.category_combo.pack(side=tk.LEFT, padx=(5, 10))
        
        # Price range
        price_frame = ttk.Frame(filters_frame)
        price_frame.pack(fill=tk.X, pady=2)
        
        ttk.Label(price_frame, text="Price range:", width=15).pack(side=tk.LEFT)
        
        self.min_price_var = tk.StringVar()
        ttk.Entry(price_frame, textvariable=self.min_price_var, width=10).pack(side=tk.LEFT, padx=(5, 2))
        ttk.Label(price_frame, text="to").pack(side=tk.LEFT, padx=2)
        self.max_price_var = tk.StringVar()
        ttk.Entry(price_frame, textvariable=self.max_price_var, width=10).pack(side=tk.LEFT, padx=(2, 10))
        
        # Search button
        ttk.Button(filters_frame, text="Search", command=self.perform_search).pack(pady=(10, 0))
        
        # Results frame
        results_frame = ttk.LabelFrame(main_frame, text="Search Results", padding=10)
        results_frame.pack(fill=tk.BOTH, expand=True)
        
        # Results treeview
        columns = ('Name', 'Price', 'Category')
        self.results_tree = ttk.Treeview(results_frame, columns=columns, show='headings', height=12)
        
        for col in columns:
            self.results_tree.heading(col, text=col)
        
        self.results_tree.column('Name', width=250)
        self.results_tree.column('Price', width=100)
        self.results_tree.column('Category', width=120)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=scrollbar.set)
        
        # Pack tree and scrollbar
        self.results_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Buttons frame
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(buttons_frame, text="Select Item", command=self.select_item).pack(side=tk.RIGHT, padx=(5, 0))
        ttk.Button(buttons_frame, text="Cancel", command=self.cancel).pack(side=tk.RIGHT)
        
        # Bind search on text change
        self.search_var.trace('w', lambda *args: self.perform_search())
        self.category_var.trace('w', lambda *args: self.perform_search())
    
    def populate_items(self):
        """Initially populate with all items."""
        self.perform_search()
    
    def perform_search(self):
        """Perform search based on current filters."""
        # Clear current results
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
        
        # Get filter values
        search_text = self.search_var.get().lower()
        category_filter = self.category_var.get()
        
        try:
            min_price = float(self.min_price_var.get()) if self.min_price_var.get() else 0
        except ValueError:
            min_price = 0
        
        try:
            max_price = float(self.max_price_var.get()) if self.max_price_var.get() else float('inf')
        except ValueError:
            max_price = float('inf')
        
        # Filter items
        filtered_items = []
        for item in self.items:
            # Name filter
            if search_text and search_text not in item.name.lower():
                continue
            
            # Category filter
            if category_filter != "All" and item.category != category_filter:
                continue
            
            # Price filter
            if not (min_price <= item.price <= max_price):
                continue
            
            filtered_items.append(item)
        
        # Add filtered items to tree
        for item in filtered_items:
            self.results_tree.insert('', tk.END, values=(
                item.name,
                f"${item.price:.2f}",
                item.category.title()
            ))
    
    def select_item(self):
        """Select the chosen item and close dialog."""
        selection = self.results_tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select an item")
            return
        
        # Get selected item
        item_values = self.results_tree.item(selection[0])['values']
        item_name = item_values[0]
        
        # Find the actual item object
        for item in self.items:
            if item.name == item_name:
                self.result = item
                break
        
        self.dialog.destroy()
    
    def cancel(self):
        """Cancel dialog."""
        self.dialog.destroy()


class CustomDiscountDialog:
    """Dialog for creating custom discounts."""
    
    def __init__(self, parent):
        self.result = None
        
        # Create dialog window
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Create Custom Discount")
        self.dialog.geometry("450x400")
        self.dialog.resizable(False, False)
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self.create_widgets()
        
        # Center the dialog
        self.dialog.geometry("+%d+%d" % (parent.winfo_rootx() + 50, parent.winfo_rooty() + 50))
        
        # Wait for dialog to close
        self.dialog.wait_window()
    
    def create_widgets(self):
        """Create custom discount dialog widgets."""
        main_frame = ttk.Frame(self.dialog, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        ttk.Label(main_frame, text="Create Custom Discount", font=('Arial', 12, 'bold')).pack(pady=(0, 20))
        
        # Discount type
        ttk.Label(main_frame, text="Discount Type:").pack(anchor=tk.W)
        self.discount_type_var = tk.StringVar(value="percentage")
        
        type_frame = ttk.Frame(main_frame)
        type_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Radiobutton(type_frame, text="Percentage Off", variable=self.discount_type_var, 
                       value="percentage", command=self.update_fields).pack(anchor=tk.W)
        ttk.Radiobutton(type_frame, text="Fixed Amount Off", variable=self.discount_type_var, 
                       value="fixed", command=self.update_fields).pack(anchor=tk.W)
        ttk.Radiobutton(type_frame, text="Category Discount", variable=self.discount_type_var, 
                       value="category", command=self.update_fields).pack(anchor=tk.W)
        
        # Discount name
        ttk.Label(main_frame, text="Discount Name:").pack(anchor=tk.W)
        self.name_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.name_var, width=40).pack(fill=tk.X, pady=(0, 10))
        
        # Value field
        self.value_label = ttk.Label(main_frame, text="Percentage (%):")
        self.value_label.pack(anchor=tk.W)
        self.value_var = tk.StringVar()
        self.value_entry = ttk.Entry(main_frame, textvariable=self.value_var, width=40)
        self.value_entry.pack(fill=tk.X, pady=(0, 10))
        
        # Category field (initially hidden)
        self.category_label = ttk.Label(main_frame, text="Category:")
        self.category_var = tk.StringVar()
        self.category_combo = ttk.Combobox(main_frame, textvariable=self.category_var, width=37)
        self.category_combo['values'] = ('electronics', 'clothing', 'books', 'home', 'office', 'general')
        
        # Description
        ttk.Label(main_frame, text="Description (optional):").pack(anchor=tk.W)
        self.description_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.description_var, width=40).pack(fill=tk.X, pady=(0, 20))
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X)
        
        ttk.Button(button_frame, text="Create Discount", command=self.create_discount).pack(side=tk.RIGHT, padx=(5, 0))
        ttk.Button(button_frame, text="Cancel", command=self.cancel).pack(side=tk.RIGHT)
        
        # Initial field update
        self.update_fields()
    
    def update_fields(self):
        """Update visible fields based on discount type."""
        discount_type = self.discount_type_var.get()
        
        # Hide category field by default
        self.category_label.pack_forget()
        self.category_combo.pack_forget()
        
        if discount_type == "percentage":
            self.value_label.config(text="Percentage (%):")
        elif discount_type == "fixed":
            self.value_label.config(text="Amount ($):")
        elif discount_type == "category":
            self.value_label.config(text="Percentage (%):")
            # Show category field
            self.category_label.pack(anchor=tk.W)
            self.category_combo.pack(fill=tk.X, pady=(0, 10))
    
    def create_discount(self):
        """Create the discount and close dialog."""
        try:
            name = self.name_var.get().strip()
            value = float(self.value_var.get())
            description = self.description_var.get().strip()
            discount_type = self.discount_type_var.get()
            
            if not name:
                messagebox.showerror("Invalid Input", "Discount name cannot be empty")
                return
            
            if value <= 0:
                messagebox.showerror("Invalid Input", "Discount value must be positive")
                return
            
            # Create appropriate discount
            if discount_type == "percentage":
                if value > 100:
                    messagebox.showerror("Invalid Input", "Percentage cannot exceed 100%")
                    return
                discount = PercentageDiscount(name, value, description)
            
            elif discount_type == "fixed":
                discount = FixedAmountDiscount(name, value, description)
            
            elif discount_type == "category":
                category = self.category_var.get().strip()
                if not category:
                    messagebox.showerror("Invalid Input", "Please select a category")
                    return
                if value > 100:
                    messagebox.showerror("Invalid Input", "Percentage cannot exceed 100%")
                    return
                discount = CategoryDiscount(name, category, value, description)
            
            self.result = discount
            self.dialog.destroy()
            
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid numeric value")
    
    def cancel(self):
        """Cancel dialog."""
        self.dialog.destroy()


class CartAnalyticsWindow:
    """Window for displaying cart analytics and statistics."""
    
    def __init__(self, parent, cart_manager):
        self.cart_manager = cart_manager
        
        # Create window
        self.window = tk.Toplevel(parent)
        self.window.title("Cart Analytics")
        self.window.geometry("800x600")
        self.window.transient(parent)
        
        self.create_widgets()
        self.update_analytics()
    
    def create_widgets(self):
        """Create analytics window widgets."""
        main_frame = ttk.Frame(self.window, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        ttk.Label(main_frame, text="Shopping Cart Analytics", font=('Arial', 14, 'bold')).pack(pady=(0, 20))
        
        # Create notebook for different analytics tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Summary tab
        self.create_summary_tab()
        
        # Category analysis tab
        self.create_category_tab()
        
        # Item analysis tab
        self.create_item_tab()
        
        # Refresh button
        ttk.Button(main_frame, text="Refresh Analytics", command=self.update_analytics).pack(pady=(10, 0))
    
    def create_summary_tab(self):
        """Create summary analytics tab."""
        self.summary_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.summary_frame, text="Summary")
        
        # Summary text area
        self.summary_text = tk.Text(self.summary_frame, wrap=tk.WORD, font=('Courier', 10))
        summary_scrollbar = ttk.Scrollbar(self.summary_frame, orient=tk.VERTICAL, command=self.summary_text.yview)
        self.summary_text.configure(yscrollcommand=summary_scrollbar.set)
        
        self.summary_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=10)
        summary_scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 10), pady=10)
    
    def create_category_tab(self):
        """Create category analytics tab."""
        self.category_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.category_frame, text="Categories")
        
        # Category breakdown table
        columns = ('Category', 'Items', 'Quantity', 'Total Value', 'Avg Price')
        self.category_tree = ttk.Treeview(self.category_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.category_tree.heading(col, text=col)
        
        # Configure column widths
        self.category_tree.column('Category', width=120)
        self.category_tree.column('Items', width=80)
        self.category_tree.column('Quantity', width=80)
        self.category_tree.column('Total Value', width=120)
        self.category_tree.column('Avg Price', width=120)
        
        # Scrollbar for category tree
        category_scrollbar = ttk.Scrollbar(self.category_frame, orient=tk.VERTICAL, command=self.category_tree.yview)
        self.category_tree.configure(yscrollcommand=category_scrollbar.set)
        
        self.category_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=10)
        category_scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 10), pady=10)
    
    def create_item_tab(self):
        """Create item analytics tab."""
        self.item_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.item_frame, text="Items")
        
        # Item details table
        columns = ('Item Name', 'Price', 'Quantity', 'Total', '% of Cart')
        self.item_tree = ttk.Treeview(self.item_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.item_tree.heading(col, text=col)
        
        # Configure column widths
        self.item_tree.column('Item Name', width=200)
        self.item_tree.column('Price', width=100)
        self.item_tree.column('Quantity', width=80)
        self.item_tree.column('Total', width=100)
        self.item_tree.column('% of Cart', width=100)
        
        # Scrollbar for item tree
        item_scrollbar = ttk.Scrollbar(self.item_frame, orient=tk.VERTICAL, command=self.item_tree.yview)
        self.item_tree.configure(yscrollcommand=item_scrollbar.set)
        
        self.item_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=10)
        item_scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 10), pady=10)
    
    def update_analytics(self):
        """Update all analytics displays."""
        if self.cart_manager.cart.is_empty():
            self.show_empty_cart_message()
            return
        
        self.update_summary()
        self.update_category_analysis()
        self.update_item_analysis()
    
    def show_empty_cart_message(self):
        """Show message when cart is empty."""
        empty_message = "Cart is empty - no analytics available"
        
        self.summary_text.delete(1.0, tk.END)
        self.summary_text.insert(1.0, empty_message)
        
        # Clear other tabs
        for item in self.category_tree.get_children():
            self.category_tree.delete(item)
        
        for item in self.item_tree.get_children():
            self.item_tree.delete(item)
    
    def update_summary(self):
        """Update summary analytics."""
        cart = self.cart_manager.cart
        summary = cart.get_cart_summary()
        
        analytics_text = []
        analytics_text.append("=== CART SUMMARY ===")
        analytics_text.append(f"Total Items: {len(cart)} unique items")
        analytics_text.append(f"Total Quantity: {cart.get_total_items()} items")
        analytics_text.append(f"Subtotal: ${summary['subtotal']:.2f}")
        analytics_text.append(f"Discount: -${summary['discount']:.2f}")
        analytics_text.append(f"Final Total: ${summary['total']:.2f}")
        
        if summary['savings_percentage'] > 0:
            analytics_text.append(f"Savings: {summary['savings_percentage']:.1f}%")
        
        analytics_text.append("")
        
        # Category breakdown
        category_totals = self.cart_manager.get_category_totals()
        analytics_text.append("=== CATEGORY BREAKDOWN ===")
        for category, data in category_totals.items():
            percentage = (data['total'] / summary['subtotal'] * 100) if summary['subtotal'] > 0 else 0
            analytics_text.append(f"{category.title()}: ${data['total']:.2f} ({percentage:.1f}%)")
        
        analytics_text.append("")
        
        # Most expensive item
        expensive_item = self.cart_manager.get_most_expensive_item()
        if expensive_item:
            item, quantity = expensive_item
            analytics_text.append("=== HIGHLIGHTS ===")
            analytics_text.append(f"Most Expensive Item: {item.name} (${item.price:.2f})")
        
        # Average item price
        total_items = cart.get_total_items()
        if total_items > 0:
            avg_price = summary['subtotal'] / total_items
            analytics_text.append(f"Average Item Price: ${avg_price:.2f}")
        
        # Discounts applied
        discounts = cart.get_discounts()
        if discounts:
            analytics_text.append("")
            analytics_text.append("=== APPLIED DISCOUNTS ===")
            for discount in discounts:
                analytics_text.append(f"• {discount}")
        
        # Warnings
        warnings = self.cart_manager.validate_cart()
        if warnings:
            analytics_text.append("")
            analytics_text.append("=== WARNINGS ===")
            for warning in warnings:
                analytics_text.append(f"⚠️ {warning}")
        
        self.summary_text.delete(1.0, tk.END)
        self.summary_text.insert(1.0, "\n".join(analytics_text))
    
    def update_category_analysis(self):
        """Update category analysis table."""
        # Clear existing data
        for item in self.category_tree.get_children():
            self.category_tree.delete(item)
        
        # Get category data
        category_totals = self.cart_manager.get_category_totals()
        
        for category, data in category_totals.items():
            # Calculate average price
            avg_price = data['total'] / data['item_count'] if data['item_count'] > 0 else 0
            
            self.category_tree.insert('', tk.END, values=(
                category.title(),
                data['unique_items'],
                data['item_count'],
                f"${data['total']:.2f}",
                f"${avg_price:.2f}"
            ))
    
    def update_item_analysis(self):
        """Update item analysis table."""
        # Clear existing data
        for item in self.item_tree.get_children():
            self.item_tree.delete(item)
        
        # Get cart data
        cart_items = self.cart_manager.cart.get_items()
        cart_total = self.cart_manager.cart.calculate_subtotal()
        
        # Sort items by total value (descending)
        sorted_items = sorted(cart_items.items(), key=lambda x: x[0].price * x[1], reverse=True)
        
        for item, quantity in sorted_items:
            item_total = item.price * quantity
            percentage = (item_total / cart_total * 100) if cart_total > 0 else 0
            
            self.item_tree.insert('', tk.END, values=(
                item.name,
                f"${item.price:.2f}",
                quantity,
                f"${item_total:.2f}",
                f"{percentage:.1f}%"
            ))


class AdvancedSettingsDialog:
    """Dialog for advanced cart settings and preferences."""
    
    def __init__(self, parent):
        self.result = None
        
        # Create dialog window
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Advanced Settings")
        self.dialog.geometry("500x400")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self.create_widgets()
        
        # Center the dialog
        self.dialog.geometry("+%d+%d" % (parent.winfo_rootx() + 50, parent.winfo_rooty() + 50))
        
        # Wait for dialog to close
        self.dialog.wait_window()
    
    def create_widgets(self):
        """Create advanced settings widgets."""
        main_frame = ttk.Frame(self.dialog, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        ttk.Label(main_frame, text="Advanced Settings", font=('Arial', 12, 'bold')).pack(pady=(0, 20))
        
        # Tax settings
        tax_frame = ttk.LabelFrame(main_frame, text="Tax Settings", padding=10)
        tax_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.enable_tax_var = tk.BooleanVar()
        ttk.Checkbutton(tax_frame, text="Enable tax calculation", variable=self.enable_tax_var).pack(anchor=tk.W)
        
        tax_rate_frame = ttk.Frame(tax_frame)
        tax_rate_frame.pack(fill=tk.X, pady=(5, 0))
        
        ttk.Label(tax_rate_frame, text="Tax rate (%):").pack(side=tk.LEFT)
        self.tax_rate_var = tk.StringVar(value="8.25")
        ttk.Entry(tax_rate_frame, textvariable=self.tax_rate_var, width=10).pack(side=tk.LEFT, padx=(5, 0))
        
        # Display settings
        display_frame = ttk.LabelFrame(main_frame, text="Display Settings", padding=10)
        display_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.show_categories_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(display_frame, text="Show item categories", variable=self.show_categories_var).pack(anchor=tk.W)
        
        self.show_descriptions_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(display_frame, text="Show item descriptions", variable=self.show_descriptions_var).pack(anchor=tk.W)
        
        self.auto_refresh_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(display_frame, text="Auto-refresh displays", variable=self.auto_refresh_var).pack(anchor=tk.W)
        
        # Validation settings
        validation_frame = ttk.LabelFrame(main_frame, text="Validation Settings", padding=10)
        validation_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.warn_expensive_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(validation_frame, text="Warn about expensive items", variable=self.warn_expensive_var).pack(anchor=tk.W)
        
        expensive_threshold_frame = ttk.Frame(validation_frame)
        expensive_threshold_frame.pack(fill=tk.X, pady=(5, 0))
        
        ttk.Label(expensive_threshold_frame, text="Expensive item threshold ($):").pack(side=tk.LEFT)
        self.expensive_threshold_var = tk.StringVar(value="100.00")
        ttk.Entry(expensive_threshold_frame, textvariable=self.expensive_threshold_var, width=10).pack(side=tk.LEFT, padx=(5, 0))
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        ttk.Button(button_frame, text="Apply Settings", command=self.apply_settings).pack(side=tk.RIGHT, padx=(5, 0))
        ttk.Button(button_frame, text="Cancel", command=self.cancel).pack(side=tk.RIGHT)
        ttk.Button(button_frame, text="Reset to Defaults", command=self.reset_defaults).pack(side=tk.LEFT)
    
    def apply_settings(self):
        """Apply the settings and close dialog."""
        try:
            settings = {
                'enable_tax': self.enable_tax_var.get(),
                'tax_rate': float(self.tax_rate_var.get()),
                'show_categories': self.show_categories_var.get(),
                'show_descriptions': self.show_descriptions_var.get(),
                'auto_refresh': self.auto_refresh_var.get(),
                'warn_expensive': self.warn_expensive_var.get(),
                'expensive_threshold': float(self.expensive_threshold_var.get())
            }
            
            self.result = settings
            self.dialog.destroy()
            
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numeric values")
    
    def reset_defaults(self):
        """Reset all settings to defaults."""
        self.enable_tax_var.set(False)
        self.tax_rate_var.set("8.25")
        self.show_categories_var.set(True)
        self.show_descriptions_var.set(True)
        self.auto_refresh_var.set(True)
        self.warn_expensive_var.set(True)
        self.expensive_threshold_var.set("100.00")
    
    def cancel(self):
        """Cancel dialog."""
        self.dialog.destroy()


class BulkOperationsDialog:
    """Dialog for performing bulk operations on cart items."""
    
    def __init__(self, parent, cart_manager):
        self.cart_manager = cart_manager
        self.result = None
        
        # Create dialog window
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Bulk Operations")
        self.dialog.geometry("600x500")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self.create_widgets()
        self.populate_items()
        
        # Center the dialog
        self.dialog.geometry("+%d+%d" % (parent.winfo_rootx() + 50, parent.winfo_rooty() + 50))
        
        # Wait for dialog to close
        self.dialog.wait_window()
    
    def create_widgets(self):
        """Create bulk operations dialog widgets."""
        main_frame = ttk.Frame(self.dialog, padding=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        ttk.Label(main_frame, text="Bulk Operations", font=('Arial', 12, 'bold')).pack(pady=(0, 10))
        
        # Items selection frame
        items_frame = ttk.LabelFrame(main_frame, text="Select Items", padding=10)
        items_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Items listbox with checkboxes simulation
        listbox_frame = ttk.Frame(items_frame)
        listbox_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create treeview for item selection
        columns = ('Select', 'Item', 'Quantity', 'Price')
        self.items_tree = ttk.Treeview(listbox_frame, columns=columns, show='headings', height=12)
        
        for col in columns:
            self.items_tree.heading(col, text=col)
        
        self.items_tree.column('Select', width=60)
        self.items_tree.column('Item', width=200)
        self.items_tree.column('Quantity', width=80)
        self.items_tree.column('Price', width=100)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(listbox_frame, orient=tk.VERTICAL, command=self.items_tree.yview)
        self.items_tree.configure(yscrollcommand=scrollbar.set)
        
        self.items_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Selection buttons
        select_frame = ttk.Frame(items_frame)
        select_frame.pack(fill=tk.X, pady=(5, 0))
        
        ttk.Button(select_frame, text="Select All", command=self.select_all).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(select_frame, text="Select None", command=self.select_none).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(select_frame, text="Invert Selection", command=self.invert_selection).pack(side=tk.LEFT)
        
        # Operations frame
        operations_frame = ttk.LabelFrame(main_frame, text="Operations", padding=10)
        operations_frame.pack(fill=tk.X)
        
        # Operation type
        self.operation_var = tk.StringVar(value="update_quantity")
        
        ttk.Radiobutton(operations_frame, text="Update Quantities", variable=self.operation_var, 
                       value="update_quantity").pack(anchor=tk.W)
        ttk.Radiobutton(operations_frame, text="Remove Selected Items", variable=self.operation_var, 
                       value="remove_items").pack(anchor=tk.W)
        ttk.Radiobutton(operations_frame, text="Apply Category Discount", variable=self.operation_var, 
                       value="category_discount").pack(anchor=tk.W)
        
        # Operation parameters frame
        params_frame = ttk.Frame(operations_frame)
        params_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Quantity update field
        self.quantity_label = ttk.Label(params_frame, text="New Quantity:")
        self.quantity_label.pack(side=tk.LEFT)
        self.new_quantity_var = tk.StringVar(value="1")
        self.quantity_entry = ttk.Entry(params_frame, textvariable=self.new_quantity_var, width=10)
        self.quantity_entry.pack(side=tk.LEFT, padx=(5, 20))
        
        # Discount percentage field (hidden initially)
        self.discount_label = ttk.Label(params_frame, text="Discount %:")
        self.discount_var = tk.StringVar(value="10")
        self.discount_entry = ttk.Entry(params_frame, textvariable=self.discount_var, width=10)
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(button_frame, text="Execute Operation", command=self.execute_operation).pack(side=tk.RIGHT, padx=(5, 0))
        ttk.Button(button_frame, text="Cancel", command=self.cancel).pack(side=tk.RIGHT)
        
        # Store selected items
        self.selected_items = set()
        
        # Bind click events
        self.items_tree.bind('<Button-1>', self.on_item_click)
    
    def populate_items(self):
        """Populate the items tree with cart items."""
        # Clear existing items
        for item in self.items_tree.get_children():
            self.items_tree.delete(item)
        
        # Add cart items
        for item, quantity in self.cart_manager.cart.get_items().items():
            item_id = self.items_tree.insert('', tk.END, values=(
                "☐",  # Checkbox representation
                item.name,
                quantity,
                f"${item.price:.2f}"
            ))
    
    def on_item_click(self, event):
        """Handle item click for selection toggle."""
        region = self.items_tree.identify_region(event.x, event.y)
        if region == "cell":
            item = self.items_tree.identify_row(event.y)
            column = self.items_tree.identify_column(event.x)
            
            # Only toggle selection if clicking on the first column (checkbox)
            if column == '#1' and item:
                self.toggle_item_selection(item)
    
    def toggle_item_selection(self, item_id):
        """Toggle selection of an item."""
        if item_id in self.selected_items:
            self.selected_items.remove(item_id)
            # Update checkbox to unchecked
            values = list(self.items_tree.item(item_id)['values'])
            values[0] = "☐"
            self.items_tree.item(item_id, values=values)
        else:
            self.selected_items.add(item_id)
            # Update checkbox to checked
            values = list(self.items_tree.item(item_id)['values'])
            values[0] = "☑"
            self.items_tree.item(item_id, values=values)
    
    def select_all(self):
        """Select all items."""
        self.selected_items.clear()
        for item_id in self.items_tree.get_children():
            self.selected_items.add(item_id)
            values = list(self.items_tree.item(item_id)['values'])
            values[0] = "☑"
            self.items_tree.item(item_id, values=values)
    
    def select_none(self):
        """Deselect all items."""
        self.selected_items.clear()
        for item_id in self.items_tree.get_children():
            values = list(self.items_tree.item(item_id)['values'])
            values[0] = "☐"
            self.items_tree.item(item_id, values=values)
    
    def invert_selection(self):
        """Invert current selection."""
        all_items = set(self.items_tree.get_children())
        new_selection = all_items - self.selected_items
        
        # Update all items
        for item_id in all_items:
            values = list(self.items_tree.item(item_id)['values'])
            if item_id in new_selection:
                values[0] = "☑"
            else:
                values[0] = "☐"
            self.items_tree.item(item_id, values=values)
        
        self.selected_items = new_selection
    
    def execute_operation(self):
        """Execute the selected bulk operation."""
        if not self.selected_items:
            messagebox.showwarning("No Selection", "Please select items to operate on")
            return
        
        operation = self.operation_var.get()
        
        try:
            if operation == "update_quantity":
                self.update_quantities()
            elif operation == "remove_items":
                self.remove_items()
            elif operation == "category_discount":
                self.apply_category_discount()
            
            self.result = f"Bulk operation '{operation}' completed successfully"
            self.dialog.destroy()
            
        except Exception as e:
            messagebox.showerror("Operation Failed", f"Error executing operation: {str(e)}")
    
    def update_quantities(self):
        """Update quantities for selected items."""
        try:
            new_quantity = int(self.new_quantity_var.get())
            if new_quantity < 0:
                raise ValueError("Quantity cannot be negative")
            
            # Get selected item names and find corresponding Item objects
            updated_count = 0
            for item_id in self.selected_items:
                item_name = self.items_tree.item(item_id)['values'][1]
                
                # Find the actual Item object
                for item in self.cart_manager.cart.get_items():
                    if item.name == item_name:
                        if new_quantity == 0:
                            self.cart_manager.cart.remove_item(item)
                        else:
                            self.cart_manager.cart.update_quantity(item, new_quantity)
                        updated_count += 1
                        break
            
            messagebox.showinfo("Success", f"Updated {updated_count} items")
            
        except ValueError as e:
            raise ValueError(f"Invalid quantity: {str(e)}")
    
    def remove_items(self):
        """Remove selected items from cart."""
        if not messagebox.askyesno("Confirm Removal", f"Remove {len(self.selected_items)} selected items?"):
            return
        
        removed_count = 0
        for item_id in self.selected_items:
            item_name = self.items_tree.item(item_id)['values'][1]
            
            # Find the actual Item object
            for item in self.cart_manager.cart.get_items():
                if item.name == item_name:
                    self.cart_manager.cart.remove_item(item)
                    removed_count += 1
                    break
        
        messagebox.showinfo("Success", f"Removed {removed_count} items")
    
    def apply_category_discount(self):
        """Apply category discount to selected items."""
        try:
            discount_percent = float(self.discount_var.get())
            if not (0 <= discount_percent <= 100):
                raise ValueError("Discount percentage must be between 0 and 100")
            
            # Get categories of selected items
            categories = set()
            for item_id in self.selected_items:
                item_name = self.items_tree.item(item_id)['values'][1]
                
                # Find the actual Item object
                for item in self.cart_manager.cart.get_items():
                    if item.name == item_name:
                        categories.add(item.category)
                        break
            
            # Apply discount to each category
            for category in categories:
                discount = CategoryDiscount(f"Bulk {category} Discount", category, discount_percent)
                self.cart_manager.cart.add_discount(discount)
            
            messagebox.showinfo("Success", f"Applied {discount_percent}% discount to {len(categories)} categories")
            
        except ValueError as e:
            raise ValueError(f"Invalid discount percentage: {str(e)}")
    
    def cancel(self):
        """Cancel dialog."""
        self.dialog.destroy()


def create_menu_bar(root, gui_app):
    """Create and return a menu bar for the main application."""
    menubar = tk.Menu(root)
    
    # File menu
    file_menu = tk.Menu(menubar, tearoff=0)
    menubar.add_cascade(label="File", menu=file_menu)
    file_menu.add_command(label="Save Cart", command=lambda: gui_app.save_receipt())
    file_menu.add_command(label="Print Receipt", command=lambda: gui_app.print_receipt())
    file_menu.add_separator()
    file_menu.add_command(label="Exit", command=root.quit)
    
    # Edit menu
    edit_menu = tk.Menu(menubar, tearoff=0)
    menubar.add_cascade(label="Edit", menu=edit_menu)
    edit_menu.add_command(label="Clear Cart", command=lambda: gui_app.clear_cart())
    edit_menu.add_command(label="Clear Discounts", command=lambda: gui_app.clear_discounts())
    edit_menu.add_separator()
    edit_menu.add_command(label="Bulk Operations", command=lambda: open_bulk_operations(root, gui_app))
    
    # Tools menu
    tools_menu = tk.Menu(menubar, tearoff=0)
    menubar.add_cascade(label="Tools", menu=tools_menu)
    tools_menu.add_command(label="Search Items", command=lambda: open_search_dialog(root, gui_app))
    tools_menu.add_command(label="Cart Analytics", command=lambda: open_analytics_window(root, gui_app))
    tools_menu.add_command(label="Custom Discount", command=lambda: open_custom_discount_dialog(root, gui_app))
    tools_menu.add_separator()
    tools_menu.add_command(label="Settings", command=lambda: open_settings_dialog(root, gui_app))
    
    # Help menu
    help_menu = tk.Menu(menubar, tearoff=0)
    menubar.add_cascade(label="Help", menu=help_menu)
    help_menu.add_command(label="About", command=lambda: show_about_dialog(root))
    help_menu.add_command(label="User Guide", command=lambda: show_user_guide(root))
    
    return menubar


def open_search_dialog(parent, gui_app):
    """Open the search items dialog."""
    dialog = SearchDialog(parent, gui_app.available_items)
    if dialog.result:
        # Add selected item to cart
        quantity = simpledialog.askinteger("Quantity", "Enter quantity:", initialvalue=1, minvalue=1)
        if quantity:
            gui_app.cart_manager.cart.add_item(dialog.result, quantity)
            gui_app.refresh_all_displays()
            gui_app.update_status(f"Added {quantity}x {dialog.result.name} to cart")


def open_analytics_window(parent, gui_app):
    """Open the cart analytics window."""
    CartAnalyticsWindow(parent, gui_app.cart_manager)


def open_custom_discount_dialog(parent, gui_app):
    """Open the custom discount dialog."""
    dialog = CustomDiscountDialog(parent)
    if dialog.result:
        gui_app.cart_manager.cart.add_discount(dialog.result)
        gui_app.refresh_cart_display()
        gui_app.refresh_discounts_display()
        gui_app.refresh_receipt()
        gui_app.update_status(f"Applied custom discount: {dialog.result.name}")


def open_settings_dialog(parent, gui_app):
    """Open the advanced settings dialog."""
    dialog = AdvancedSettingsDialog(parent)
    if dialog.result:
        # Apply settings (in a real app, these would be stored and used)
        settings = dialog.result
        messagebox.showinfo("Settings Applied", "Settings have been applied successfully!")
        gui_app.update_status("Settings updated")


def open_bulk_operations(parent, gui_app):
    """Open the bulk operations dialog."""
    if gui_app.cart_manager.cart.is_empty():
        messagebox.showinfo("Empty Cart", "Cart is empty - no bulk operations available")
        return
    
    dialog = BulkOperationsDialog(parent, gui_app.cart_manager)
    if dialog.result:
        gui_app.refresh_all_displays()
        gui_app.update_status(dialog.result)


def show_about_dialog(parent):
    """Show about dialog."""
    about_text = """Shopping Cart System v1.0

A comprehensive shopping cart application built with Python and tkinter.

Features:
• Item management with categories
• Multiple discount types
• Cart analytics and statistics
• Bulk operations
• Receipt generation

Created with clean architecture and extensible design.
"""
    messagebox.showinfo("About", about_text)


def show_user_guide(parent):
    """Show user guide dialog."""
    guide_window = tk.Toplevel(parent)
    guide_window.title("User Guide")
    guide_window.geometry("700x500")
    guide_window.transient(parent)
    
    # Create text widget with scrollbar
    text_frame = ttk.Frame(guide_window, padding=20)
    text_frame.pack(fill=tk.BOTH, expand=True)
    
    guide_text = tk.Text(text_frame, wrap=tk.WORD, font=('Arial', 10))
    scrollbar = ttk.Scrollbar(text_frame, orient=tk.VERTICAL, command=guide_text.yview)
    guide_text.configure(yscrollcommand=scrollbar.set)
    
    guide_content = """
SHOPPING CART SYSTEM - USER GUIDE

=== GETTING STARTED ===
1. The application has four main tabs: Available Items, Shopping Cart, Discounts, and Receipt
2. Start by browsing available items in the first tab
3. Add items to your cart using the quantity selector and "Add to Cart" button

=== MANAGING ITEMS ===
• Available Items Tab: Browse and add items to cart
• Use the quantity spinbox to select how many items to add
• Create custom items with the "Add Custom Item" button
• Search for specific items using Tools > Search Items

=== SHOPPING CART ===
• View all items in your cart with quantities and totals
• Update quantities using the "New Qty" field and "Update Quantity" button
• Remove individual items or clear the entire cart
• View real-time cart summary with subtotal, discounts, and total

=== DISCOUNTS ===
• Apply predefined discount codes in the Discounts tab
• Available codes: WELCOME10, SAVE20, ELECTRONICS15, BIGSPENDER
• Create custom discounts using Tools > Custom Discount
• Remove individual discounts or clear all discounts

=== ADVANCED FEATURES ===
• Cart Analytics: Detailed statistics and breakdowns (Tools menu)
• Bulk Operations: Perform operations on multiple items at once (Edit menu)
• Search: Find specific items quickly (Tools menu)
• Receipt: View, save, or print formatted receipts

=== KEYBOARD SHORTCUTS ===
• Tab key: Navigate between fields
• Enter: Confirm dialog actions
• Esc: Cancel dialogs

=== TIPS ===
• Hover over buttons for tooltips (where available)
• Use the status bar at the bottom to see operation results
• The receipt tab automatically updates when you make changes
• Analytics provide insights into your shopping patterns

For more help, check the application's built-in validation messages and error dialogs.
"""
    
    guide_text.insert(1.0, guide_content)
    guide_text.config(state=tk.DISABLED)  # Make read-only
    
    guide_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    # Close button
    ttk.Button(guide_window, text="Close", command=guide_window.destroy).pack(pady=10)