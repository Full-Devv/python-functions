"""
gui_main.py - Main GUI Application

This file contains the main GUI application for the shopping cart system.
It provides a complete graphical interface using tkinter for managing
the shopping cart with all features accessible through the GUI.
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from typing import List, Optional
from item import Item
from shopping_cart import ShoppingCart
from discount import COMMON_DISCOUNTS
from cart_manager import CartManager, create_sample_items


class ShoppingCartGUI:
    """
    Main GUI application for the shopping cart system.
    
    Provides a complete graphical interface with tabs for different functionalities:
    - Item management
    - Cart operations
    - Discount management
    - Receipt and summary
    """
    
    def __init__(self, root: tk.Tk):
        """Initialize the GUI application."""
        self.root = root
        self.root.title("Shopping Cart System")
        self.root.geometry("1000x700")
        self.root.minsize(800, 600)
        
        # Initialize cart manager
        self.cart_manager = CartManager()
        self.available_items = create_sample_items()
        
        # Create main interface
        self.setup_styles()
        self.create_widgets()
        self.refresh_all_displays()
    
    def setup_styles(self):
        """Configure ttk styles for better appearance."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure custom styles
        style.configure('Title.TLabel', font=('Arial', 12, 'bold'))
        style.configure('Header.TLabel', font=('Arial', 10, 'bold'))
        style.configure('Success.TLabel', foreground='green')
        style.configure('Error.TLabel', foreground='red')
    
    def create_widgets(self):
        """Create and layout all GUI widgets."""
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_items_tab()
        self.create_cart_tab()
        self.create_discounts_tab()
        self.create_receipt_tab()
        
        # Create bottom status bar
        self.create_status_bar()
    
    def create_items_tab(self):
        """Create the items management tab."""
        self.items_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.items_frame, text="Available Items")
        
        # Title
        ttk.Label(self.items_frame, text="Available Items", style='Title.TLabel').pack(pady=10)
        
        # Items list frame
        list_frame = ttk.Frame(self.items_frame)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20)
        
        # Items treeview
        columns = ('Name', 'Price', 'Category', 'Description')
        self.items_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        # Configure columns
        self.items_tree.heading('Name', text='Item Name')
        self.items_tree.heading('Price', text='Price ($)')
        self.items_tree.heading('Category', text='Category')
        self.items_tree.heading('Description', text='Description')
        
        self.items_tree.column('Name', width=200)
        self.items_tree.column('Price', width=100)
        self.items_tree.column('Category', width=120)
        self.items_tree.column('Description', width=300)
        
        # Scrollbar for items tree
        items_scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.items_tree.yview)
        self.items_tree.configure(yscrollcommand=items_scrollbar.set)
        
        # Pack treeview and scrollbar
        self.items_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        items_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Buttons frame
        buttons_frame = ttk.Frame(self.items_frame)
        buttons_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Quantity frame
        qty_frame = ttk.Frame(buttons_frame)
        qty_frame.pack(side=tk.LEFT)
        
        ttk.Label(qty_frame, text="Quantity:").pack(side=tk.LEFT, padx=(0, 5))
        self.quantity_var = tk.StringVar(value="1")
        self.quantity_spinbox = ttk.Spinbox(qty_frame, from_=1, to=99, width=5, textvariable=self.quantity_var)
        self.quantity_spinbox.pack(side=tk.LEFT, padx=(0, 20))
        
        # Action buttons
        ttk.Button(buttons_frame, text="Add to Cart", command=self.add_selected_item).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons_frame, text="Add Custom Item", command=self.add_custom_item).pack(side=tk.LEFT, padx=5)
        ttk.Button(buttons_frame, text="Refresh Items", command=self.refresh_items_display).pack(side=tk.LEFT, padx=5)
    
    def create_cart_tab(self):
        """Create the shopping cart tab."""
        self.cart_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.cart_frame, text="Shopping Cart")
        
        # Title
        ttk.Label(self.cart_frame, text="Shopping Cart", style='Title.TLabel').pack(pady=10)
        
        # Cart items frame
        cart_list_frame = ttk.Frame(self.cart_frame)
        cart_list_frame.pack(fill=tk.BOTH, expand=True, padx=20)
        
        # Cart treeview
        cart_columns = ('Item', 'Price', 'Quantity', 'Total')
        self.cart_tree = ttk.Treeview(cart_list_frame, columns=cart_columns, show='headings', height=12)
        
        # Configure cart columns
        for col in cart_columns:
            self.cart_tree.heading(col, text=col)
        
        self.cart_tree.column('Item', width=250)
        self.cart_tree.column('Price', width=100)
        self.cart_tree.column('Quantity', width=80)
        self.cart_tree.column('Total', width=100)
        
        # Cart scrollbar
        cart_scrollbar = ttk.Scrollbar(cart_list_frame, orient=tk.VERTICAL, command=self.cart_tree.yview)
        self.cart_tree.configure(yscrollcommand=cart_scrollbar.set)
        
        # Pack cart tree and scrollbar
        self.cart_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        cart_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Cart buttons frame
        cart_buttons_frame = ttk.Frame(self.cart_frame)
        cart_buttons_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Update quantity frame
        update_frame = ttk.Frame(cart_buttons_frame)
        update_frame.pack(side=tk.LEFT)
        
        ttk.Label(update_frame, text="New Qty:").pack(side=tk.LEFT, padx=(0, 5))
        self.new_quantity_var = tk.StringVar(value="1")
        self.new_quantity_spinbox = ttk.Spinbox(update_frame, from_=0, to=99, width=5, textvariable=self.new_quantity_var)
        self.new_quantity_spinbox.pack(side=tk.LEFT, padx=(0, 20))
        
        # Cart action buttons
        ttk.Button(cart_buttons_frame, text="Update Quantity", command=self.update_item_quantity).pack(side=tk.LEFT, padx=5)
        ttk.Button(cart_buttons_frame, text="Remove Item", command=self.remove_selected_item).pack(side=tk.LEFT, padx=5)
        ttk.Button(cart_buttons_frame, text="Clear Cart", command=self.clear_cart).pack(side=tk.LEFT, padx=5)
        
        # Cart summary frame
        summary_frame = ttk.LabelFrame(self.cart_frame, text="Cart Summary", padding=10)
        summary_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Summary labels
        self.subtotal_label = ttk.Label(summary_frame, text="Subtotal: $0.00", style='Header.TLabel')
        self.subtotal_label.pack(anchor=tk.W)
        
        self.discount_label = ttk.Label(summary_frame, text="Discount: $0.00", style='Header.TLabel')
        self.discount_label.pack(anchor=tk.W)
        
        self.total_label = ttk.Label(summary_frame, text="Total: $0.00", style='Title.TLabel')
        self.total_label.pack(anchor=tk.W)
        
        self.savings_label = ttk.Label(summary_frame, text="", style='Success.TLabel')
        self.savings_label.pack(anchor=tk.W)
    
    def create_discounts_tab(self):
        """Create the discounts management tab."""
        self.discounts_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.discounts_frame, text="Discounts")
        
        # Title
        ttk.Label(self.discounts_frame, text="Discount Management", style='Title.TLabel').pack(pady=10)
        
        # Available discounts frame
        available_frame = ttk.LabelFrame(self.discounts_frame, text="Available Discount Codes", padding=10)
        available_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Discount codes display
        self.discount_codes_text = tk.Text(available_frame, height=6, wrap=tk.WORD)
        self.discount_codes_text.pack(fill=tk.X)
        
        # Discount application frame
        apply_frame = ttk.LabelFrame(self.discounts_frame, text="Apply Discount", padding=10)
        apply_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Discount code entry
        code_frame = ttk.Frame(apply_frame)
        code_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(code_frame, text="Discount Code:").pack(side=tk.LEFT, padx=(0, 10))
        self.discount_code_var = tk.StringVar()
        self.discount_code_entry = ttk.Entry(code_frame, textvariable=self.discount_code_var, width=20)
        self.discount_code_entry.pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(code_frame, text="Apply Discount", command=self.apply_discount_code).pack(side=tk.LEFT, padx=5)
        ttk.Button(code_frame, text="Clear All Discounts", command=self.clear_discounts).pack(side=tk.LEFT, padx=5)
        
        # Applied discounts frame
        applied_frame = ttk.LabelFrame(self.discounts_frame, text="Applied Discounts", padding=10)
        applied_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Applied discounts list
        self.applied_discounts_listbox = tk.Listbox(applied_frame, height=8)
        self.applied_discounts_listbox.pack(fill=tk.BOTH, expand=True)
        
        # Remove discount button
        ttk.Button(applied_frame, text="Remove Selected Discount", command=self.remove_selected_discount).pack(pady=5)
    
    def create_receipt_tab(self):
        """Create the receipt and export tab."""
        self.receipt_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.receipt_frame, text="Receipt")
        
        # Title
        ttk.Label(self.receipt_frame, text="Receipt & Export", style='Title.TLabel').pack(pady=10)
        
        # Receipt display frame
        receipt_display_frame = ttk.LabelFrame(self.receipt_frame, text="Receipt Preview", padding=10)
        receipt_display_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Receipt text area
        text_frame = ttk.Frame(receipt_display_frame)
        text_frame.pack(fill=tk.BOTH, expand=True)
        
        self.receipt_text = tk.Text(text_frame, wrap=tk.WORD, font=('Courier', 10))
        receipt_text_scrollbar = ttk.Scrollbar(text_frame, orient=tk.VERTICAL, command=self.receipt_text.yview)
        self.receipt_text.configure(yscrollcommand=receipt_text_scrollbar.set)
        
        self.receipt_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        receipt_text_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Receipt buttons frame
        receipt_buttons_frame = ttk.Frame(self.receipt_frame)
        receipt_buttons_frame.pack(fill=tk.X, padx=20, pady=10)
        
        ttk.Button(receipt_buttons_frame, text="Refresh Receipt", command=self.refresh_receipt).pack(side=tk.LEFT, padx=5)
        ttk.Button(receipt_buttons_frame, text="Save Receipt", command=self.save_receipt).pack(side=tk.LEFT, padx=5)
        ttk.Button(receipt_buttons_frame, text="Print Receipt", command=self.print_receipt).pack(side=tk.LEFT, padx=5)
        
        # Statistics frame
        stats_frame = ttk.LabelFrame(self.receipt_frame, text="Cart Statistics", padding=10)
        stats_frame.pack(fill=tk.X, padx=20, pady=10)
        
        self.stats_text = tk.Text(stats_frame, height=6, wrap=tk.WORD)
        self.stats_text.pack(fill=tk.X)
    
    def create_status_bar(self):
        """Create the bottom status bar."""
        self.status_frame = ttk.Frame(self.root)
        self.status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        self.status_label = ttk.Label(self.status_frame, text="Ready", relief=tk.SUNKEN, anchor=tk.W)
        self.status_label.pack(fill=tk.X, padx=5, pady=2)
    
    def refresh_items_display(self):
        """Refresh the available items display."""
        # Clear current items
        for item in self.items_tree.get_children():
            self.items_tree.delete(item)
        
        # Add items to tree
        for item in self.available_items:
            self.items_tree.insert('', tk.END, values=(
                item.name,
                f"${item.price:.2f}",
                item.category.title(),
                item.description or "No description"
            ))
        
        self.update_status(f"Loaded {len(self.available_items)} available items")
    
    def refresh_cart_display(self):
        """Refresh the shopping cart display."""
        # Clear current cart items
        for item in self.cart_tree.get_children():
            self.cart_tree.delete(item)
        
        # Add cart items to tree
        for item, quantity in self.cart_manager.cart.get_items().items():
            total = item.price * quantity
            self.cart_tree.insert('', tk.END, values=(
                item.name,
                f"${item.price:.2f}",
                quantity,
                f"${total:.2f}"
            ), tags=(str(id(item)),))  # Use item id as tag for identification
        
        # Update summary
        self.refresh_cart_summary()
    
    def refresh_cart_summary(self):
        """Update the cart summary display."""
        summary = self.cart_manager.cart.get_cart_summary()
        
        self.subtotal_label.config(text=f"Subtotal: ${summary['subtotal']:.2f}")
        self.discount_label.config(text=f"Discount: -${summary['discount']:.2f}")
        self.total_label.config(text=f"Total: ${summary['total']:.2f}")
        
        if summary['savings_percentage'] > 0:
            self.savings_label.config(text=f"You saved {summary['savings_percentage']:.1f}%!")
        else:
            self.savings_label.config(text="")
    
    def refresh_discounts_display(self):
        """Refresh the discounts display."""
        # Update available discount codes
        self.discount_codes_text.delete(1.0, tk.END)
        codes_info = self.cart_manager.get_available_discount_codes()
        for code, description in codes_info.items():
            self.discount_codes_text.insert(tk.END, f"{code}: {description}\n")
        
        # Update applied discounts
        self.applied_discounts_listbox.delete(0, tk.END)
        for discount in self.cart_manager.cart.get_discounts():
            self.applied_discounts_listbox.insert(tk.END, str(discount))
    
    def refresh_receipt(self):
        """Refresh the receipt display."""
        receipt = self.cart_manager.format_receipt()
        self.receipt_text.delete(1.0, tk.END)
        self.receipt_text.insert(1.0, receipt)
        
        # Update statistics
        self.refresh_statistics()
    
    def refresh_statistics(self):
        """Refresh the cart statistics display."""
        self.stats_text.delete(1.0, tk.END)
        
        if self.cart_manager.cart.is_empty():
            self.stats_text.insert(tk.END, "Cart is empty - no statistics available")
            return
        
        # Generate statistics
        stats = []
        stats.append(f"Total Items: {len(self.cart_manager.cart)}")
        stats.append(f"Total Quantity: {self.cart_manager.cart.get_total_items()}")
        
        # Category breakdown
        category_totals = self.cart_manager.get_category_totals()
        stats.append("\nCategory Breakdown:")
        for category, data in category_totals.items():
            stats.append(f"  {category.title()}: ${data['total']:.2f} ({data['item_count']} items)")
        
        # Most expensive item
        expensive_item = self.cart_manager.get_most_expensive_item()
        if expensive_item:
            item, quantity = expensive_item
            stats.append(f"\nMost Expensive: {item.name} (${item.price:.2f})")
        
        # Validation warnings
        warnings = self.cart_manager.validate_cart()
        if warnings:
            stats.append("\nWarnings:")
            for warning in warnings:
                stats.append(f"  ⚠️ {warning}")
        
        self.stats_text.insert(tk.END, "\n".join(stats))
    
    def refresh_all_displays(self):
        """Refresh all displays."""
        self.refresh_items_display()
        self.refresh_cart_display()
        self.refresh_discounts_display()
        self.refresh_receipt()
    
    def add_selected_item(self):
        """Add the selected item to cart."""
        selection = self.items_tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select an item to add")
            return
        
        # Get selected item index
        item_index = self.items_tree.index(selection[0])
        selected_item = self.available_items[item_index]
        
        try:
            quantity = int(self.quantity_var.get())
            self.cart_manager.cart.add_item(selected_item, quantity)
            self.refresh_cart_display()
            self.refresh_receipt()
            self.update_status(f"Added {quantity}x {selected_item.name} to cart")
        except ValueError as e:
            messagebox.showerror("Invalid Quantity", str(e))
    
    def add_custom_item(self):
        """Add a custom item to the available items and cart."""
        dialog = CustomItemDialog(self.root)
        if dialog.result:
            item_data = dialog.result
            try:
                custom_item = Item(
                    name=item_data['name'],
                    price=item_data['price'],
                    category=item_data['category'],
                    description=item_data['description']
                )
                
                # Add to available items
                self.available_items.append(custom_item)
                self.refresh_items_display()
                
                # Optionally add to cart
                if messagebox.askyesno("Add to Cart", f"Add {custom_item.name} to cart?"):
                    quantity = simpledialog.askinteger("Quantity", "Enter quantity:", initialvalue=1, minvalue=1)
                    if quantity:
                        self.cart_manager.cart.add_item(custom_item, quantity)
                        self.refresh_cart_display()
                        self.refresh_receipt()
                
                self.update_status(f"Created custom item: {custom_item.name}")
                
            except ValueError as e:
                messagebox.showerror("Invalid Item Data", str(e))
    
    def update_item_quantity(self):
        """Update the quantity of selected cart item."""
        selection = self.cart_tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a cart item to update")
            return
        
        try:
            new_quantity = int(self.new_quantity_var.get())
            
            # Find the selected item
            item_tag = self.cart_tree.item(selection[0])['tags'][0]
            selected_item = None
            
            for item in self.cart_manager.cart.get_items():
                if str(id(item)) == item_tag:
                    selected_item = item
                    break
            
            if selected_item:
                if new_quantity == 0:
                    self.cart_manager.cart.remove_item(selected_item)
                    self.update_status(f"Removed {selected_item.name} from cart")
                else:
                    self.cart_manager.cart.update_quantity(selected_item, new_quantity)
                    self.update_status(f"Updated {selected_item.name} quantity to {new_quantity}")
                
                self.refresh_cart_display()
                self.refresh_receipt()
            
        except ValueError:
            messagebox.showerror("Invalid Quantity", "Please enter a valid quantity")
    
    def remove_selected_item(self):
        """Remove the selected item from cart."""
        selection = self.cart_tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a cart item to remove")
            return
        
        # Find the selected item
        item_tag = self.cart_tree.item(selection[0])['tags'][0]
        selected_item = None
        
        for item in self.cart_manager.cart.get_items():
            if str(id(item)) == item_tag:
                selected_item = item
                break
        
        if selected_item:
            if messagebox.askyesno("Confirm Removal", f"Remove {selected_item.name} from cart?"):
                self.cart_manager.cart.remove_item(selected_item)
                self.refresh_cart_display()
                self.refresh_receipt()
                self.update_status(f"Removed {selected_item.name} from cart")
    
    def clear_cart(self):
        """Clear all items from cart."""
        if self.cart_manager.cart.is_empty():
            messagebox.showinfo("Empty Cart", "Cart is already empty")
            return
        
        if messagebox.askyesno("Confirm Clear", "Clear all items from cart?"):
            self.cart_manager.cart.clear()
            self.refresh_cart_display()
            self.refresh_receipt()
            self.update_status("Cart cleared")
    
    def apply_discount_code(self):
        """Apply a discount code to the cart."""
        code = self.discount_code_var.get().strip()
        if not code:
            messagebox.showwarning("No Code", "Please enter a discount code")
            return
        
        if self.cart_manager.apply_discount_by_code(code):
            self.refresh_cart_display()
            self.refresh_discounts_display()
            self.refresh_receipt()
            self.discount_code_var.set("")
            self.update_status(f"Applied discount code: {code}")
        else:
            messagebox.showerror("Invalid Code", f"Discount code '{code}' not found")
    
    def clear_discounts(self):
        """Clear all applied discounts."""
        if not self.cart_manager.cart.get_discounts():
            messagebox.showinfo("No Discounts", "No discounts applied")
            return
        
        if messagebox.askyesno("Confirm Clear", "Clear all applied discounts?"):
            self.cart_manager.cart.clear_discounts()
            self.refresh_cart_display()
            self.refresh_discounts_display()
            self.refresh_receipt()
            self.update_status("All discounts cleared")
    
    def remove_selected_discount(self):
        """Remove the selected discount."""
        selection = self.applied_discounts_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a discount to remove")
            return
        
        discount_index = selection[0]
        discounts = self.cart_manager.cart.get_discounts()
        
        if 0 <= discount_index < len(discounts):
            discount_to_remove = discounts[discount_index]
            self.cart_manager.cart.remove_discount(discount_to_remove)
            self.refresh_cart_display()
            self.refresh_discounts_display()
            self.refresh_receipt()
            self.update_status(f"Removed discount: {discount_to_remove.name}")
    
    def save_receipt(self):
        """Save the receipt to a file."""
        from tkinter import filedialog
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="Save Receipt"
        )
        
        if filename:
            try:
                receipt = self.cart_manager.format_receipt()
                with open(filename, 'w') as f:
                    f.write(receipt)
                messagebox.showinfo("Success", f"Receipt saved to {filename}")
                self.update_status(f"Receipt saved to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save receipt: {str(e)}")
    
    def print_receipt(self):
        """Print the receipt (simulation)."""
        messagebox.showinfo("Print Receipt", "Receipt sent to printer!\n(This is a simulation)")
        self.update_status("Receipt printed")
    
    def update_status(self, message: str):
        """Update the status bar message."""
        self.status_label.config(text=message)
        self.root.after(3000, lambda: self.status_label.config(text="Ready"))


class CustomItemDialog:
    """Dialog for creating custom items."""
    
    def __init__(self, parent):
        self.result = None
        
        # Create dialog window
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Add Custom Item")
        self.dialog.geometry("400x300")
        self.dialog.resizable(False, False)
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self.create_widgets()
        
        # Center the dialog
        self.dialog.geometry("+%d+%d" % (parent.winfo_rootx() + 50, parent.winfo_rooty() + 50))
        
        # Wait for dialog to close
        self.dialog.wait_window()
    
    def create_widgets(self):
        """Create dialog widgets."""
        main_frame = ttk.Frame(self.dialog, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        ttk.Label(main_frame, text="Create Custom Item", style='Title.TLabel').pack(pady=(0, 20))
        
        # Input fields
        ttk.Label(main_frame, text="Item Name:").pack(anchor=tk.W)
        self.name_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.name_var, width=40).pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(main_frame, text="Price ($):").pack(anchor=tk.W)
        self.price_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.price_var, width=40).pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(main_frame, text="Category:").pack(anchor=tk.W)
        self.category_var = tk.StringVar(value="general")
        category_combo = ttk.Combobox(main_frame, textvariable=self.category_var, width=37)
        category_combo['values'] = ('electronics', 'clothing', 'books', 'home', 'office', 'general')
        category_combo.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(main_frame, text="Description (optional):").pack(anchor=tk.W)
        self.description_var = tk.StringVar()
        ttk.Entry(main_frame, textvariable=self.description_var, width=40).pack(fill=tk.X, pady=(0, 20))
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X)
        
        ttk.Button(button_frame, text="Create Item", command=self.create_item).pack(side=tk.RIGHT, padx=(5, 0))
        ttk.Button(button_frame, text="Cancel", command=self.cancel).pack(side=tk.RIGHT)
    
    def create_item(self):
        """Create the item and close dialog."""
        try:
            name = self.name_var.get().strip()
            price = float(self.price_var.get())
            category = self.category_var.get().strip()
            description = self.description_var.get().strip() or None
            
            if not name:
                messagebox.showerror("Invalid Input", "Item name cannot be empty")
                return
            
            if price < 0:
                messagebox.showerror("Invalid Input", "Price cannot be negative")
                return
            
            self.result = {
                'name': name,
                'price': price,
                'category': category,
                'description': description
            }
            
            self.dialog.destroy()
            
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid price")
    
    def cancel(self):
        """Cancel dialog."""
        self.dialog.destroy()


def main():
    """Run the GUI application."""
    root = tk.Tk()
    app = ShoppingCartGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()