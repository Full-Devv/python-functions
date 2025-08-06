# Shopping Cart System

A comprehensive shopping cart system implemented in Python with clean architecture, extensive functionality, and a full GUI interface.

## 📁 File Structure

```
shopping_cart_system/
├── item.py              # Item model and data validation
├── discount.py          # Discount system with multiple discount types
├── shopping_cart.py     # Main shopping cart functionality
├── cart_manager.py      # High-level cart management utilities
├── main.py             # Console demo and usage examples
├── gui_main.py         # Main GUI application interface
├── gui_components.py   # Additional GUI components and dialogs
├── launch_gui.py       # GUI application launcher
└── README.md           # This documentation
```

## 🧩 Components Overview

### Core System
- **`item.py`** - Item model with validation and categories
- **`discount.py`** - Flexible discount system (percentage, fixed, category-based)
- **`shopping_cart.py`** - Core cart logic with item management
- **`cart_manager.py`** - High-level utilities and operations

### Console Interface
- **`main.py`** - Console demonstrations and examples

### GUI Interface
- **`gui_main.py`** - Main GUI application with tabbed interface
- **`gui_components.py`** - Advanced dialogs and components
- **`launch_gui.py`** - Application launcher with error handling

## 🚀 Quick Start

### Running the Console Version
```bash
python main.py
```

### Running the GUI Version
```bash
python launch_gui.py
```

## 🖥️ GUI Interface Features

### Main Application Window
The GUI provides a comprehensive interface with four main tabs:

#### 1. **Available Items Tab**
- Browse all available items in a searchable table
- Add items to cart with quantity selection
- Create custom items with detailed information
- View item categories, prices, and descriptions

#### 2. **Shopping Cart Tab**
- View all cart items with quantities and totals
- Update item quantities or remove items
- Real-time cart summary with subtotal, discounts, and total
- Clear entire cart functionality

#### 3. **Discounts Tab**
- View available discount codes and descriptions
- Apply discount codes (WELCOME10, SAVE20, ELECTRONICS15, etc.)
- See all applied discounts
- Remove individual or all discounts

#### 4. **Receipt Tab**
- Formatted receipt preview
- Save receipt to file
- Print receipt (simulated)
- Cart statistics and analytics

### Advanced GUI Features

#### **Search Dialog** (Tools → Search Items)
- Search items by name with filters
- Filter by category and price range
- Real-time search results
- Direct add-to-cart from search results

#### **Cart Analytics** (Tools → Cart Analytics)
- Comprehensive cart statistics
- Category breakdown with percentages
- Item analysis sorted by value
- Visual data representation

#### **Custom Discount Creator** (Tools → Custom Discount)
- Create percentage discounts
- Create fixed amount discounts  
- Create category-specific discounts
- Custom discount descriptions

#### **Bulk Operations** (Edit → Bulk Operations)
- Select multiple cart items
- Update quantities in bulk
- Remove multiple items at once
- Apply category discounts to selected items

#### **Advanced Settings** (Tools → Settings)
- Tax calculation settings
- Display preferences
- Validation thresholds
- Auto-refresh options

### Menu System
- **File Menu**: Save, print, exit
- **Edit Menu**: Clear operations, bulk actions
- **Tools Menu**: Search, analytics, custom discounts, settings
- **Help Menu**: User guide, about dialog

## 💡 Usage Examples

### Basic Console Usage
```python
from item import Item
from shopping_cart import ShoppingCart
from discount import PercentageDiscount

# Create items
laptop = Item("Gaming Laptop", 999.99, "electronics")
mouse = Item("Wireless Mouse", 29.99, "electronics")

# Create cart and add items
cart = ShoppingCart()
cart.add_item(laptop, 1)
cart.add_item(mouse, 2)

# Apply discount
discount = PercentageDiscount("Sale", 10)
cart.add_discount(discount)

# Calculate totals
print(f"Total: ${cart.calculate_total():.2f}")
```

### Advanced Cart Manager Usage
```python
from cart_manager import CartManager

manager = CartManager()

# Apply discount by code
manager.apply_discount_by_code("WELCOME10")

# Get analytics
category_totals = manager.get_category_totals()
for category, data in category_totals.items():
    print(f"{category}: ${data['total']:.2f}")

# Generate receipt
print(manager.format_receipt())
```

## 🛠️ Features

### Core Functionality
- ✅ Add/remove/update items with quantities
- ✅ Multiple discount types (percentage, fixed, category)
- ✅ Stackable discounts with validation
- ✅ Real-time total calculations
- ✅ Cart validation and warnings

### GUI Features
- ✅ Intuitive tabbed interface
- ✅ Item search and filtering
- ✅ Bulk operations on multiple items
- ✅ Advanced analytics and statistics
- ✅ Custom item and discount creation
- ✅ Receipt generation and export
- ✅ Settings and preferences
- ✅ Complete menu system
- ✅ Status bar with operation feedback
- ✅ Error handling with user-friendly dialogs

### Data Management
- ✅ Category-based organization
- ✅ Item validation and error handling
- ✅ Export/import capabilities
- ✅ Session persistence during runtime

## 🎯 GUI Screenshots & Navigation

### Main Interface Layout
```
┌─────────────────────────────────────────────────────┐
│ File Edit Tools Help                                │ Menu Bar
├─────────────────────────────────────────────────────┤
│ [Available Items] [Cart] [Discounts] [Receipt]     │ Tab Navigation
├─────────────────────────────────────────────────────┤
│                                                     │
│            Main Content Area                        │ Current Tab Content
│                                                     │
├─────────────────────────────────────────────────────┤
│ Ready                                               │ Status Bar
└─────────────────────────────────────────────────────┘
```

### Available Items Tab Features
- **Item Table**: Name, Price, Category, Description
- **Quantity Selector**: Spinbox for item quantities
- **Action Buttons**: Add to Cart, Add Custom Item, Refresh
- **Real-time Updates**: Automatic refresh of displays

### Shopping Cart Tab Features
- **Cart Table**: Item, Price, Quantity, Total
- **Quantity Management**: Update or remove items
- **Cart Summary**: Subtotal, Discount, Total, Savings %
- **Bulk Actions**: Clear cart, update multiple items

### Discounts Tab Features
- **Available Codes Display**: All discount codes with descriptions
- **Code Entry**: Apply discounts by entering codes
- **Applied Discounts List**: View and remove active discounts
- **Custom Discounts**: Create and apply custom discount rules

### Receipt Tab Features
- **Formatted Receipt**: Professional receipt layout
- **Export Options**: Save to file, print receipt
- **Cart Statistics**: Detailed analytics and breakdowns
- **Real-time Updates**: Automatic refresh on cart changes

## 🔧 Design Principles

### Clean Architecture
- **Separation of Concerns**: Each module has specific responsibilities
- **MVC Pattern**: Model (data), View (GUI), Controller (logic)
- **Dependency Injection**: Easy testing and extension

### User Experience
- **Intuitive Interface**: Clear navigation and familiar patterns
- **Real-time Feedback**: Immediate updates and status messages
- **Error Prevention**: Validation and user-friendly error messages
- **Accessibility**: Keyboard navigation and clear visual hierarchy

### Code Quality
- **Type Annotations**: Complete type hints throughout
- **Documentation**: Comprehensive docstrings and comments
- **Error Handling**: Robust exception handling with user feedback
- **Extensibility**: Easy to add new features and components

## 🧪 Testing the System

### Console Version
```bash
python main.py
```
Runs all console demonstrations showing:
- Basic cart operations
- Discount system functionality
- Cart manager features
- Advanced capabilities

### GUI Version
```bash
python launch_gui.py
```
Launches the full GUI application with:
- Interactive item management
- Visual cart operations
- Dialog-based advanced features
- Complete user interface

## 📋 Requirements

### System Requirements
- Python 3.7 or higher
- tkinter (included with Python)
- No external dependencies required

### File Dependencies
All files must be in the same directory:
- Core system files (item.py, discount.py, etc.)
- GUI files (gui_main.py, gui_components.py)
- Launcher (launch_gui.py)

## 🎓 Learning Outcomes

This project demonstrates:

### Object-Oriented Programming
- **Classes and Objects**: Item, ShoppingCart, Discount hierarchies
- **Inheritance**: Abstract base classes and concrete implementations
- **Polymorphism**: Different discount types with common interface
- **Encapsulation**: Data validation and method organization

### GUI Development
- **Tkinter Mastery**: Widgets, layout, event handling
- **User Interface Design**: Tabs, dialogs, menus, status feedback
- **Event-Driven Programming**: User interactions and callbacks
- **State Management**: Synchronizing GUI with data models

### Data Structures and Algorithms
- **Collections**: Lists, dictionaries, sets for data management
- **Search and Filter**: Item searching and category filtering
- **Validation**: Input validation and error handling
- **Analytics**: Statistical calculations and data aggregation

### Software Architecture
- **Modular Design**: Separate files for different concerns
- **Design Patterns**: Strategy (discounts), Observer (GUI updates)
- **Error Handling**: Graceful error recovery and user feedback
- **Documentation**: Code documentation and user guides

## 🚀 Potential Extensions

### Business Logic
- **Tax Calculation**: Regional tax rates and calculations
- **Shipping**: Weight-based and location-based shipping costs
- **Inventory Management**: Stock levels and availability tracking
- **User Accounts**: Multiple carts per user, saved preferences

### Technical Enhancements
- **Database Integration**: Persistent storage with SQLite/PostgreSQL
- **Web Interface**: Flask/Django web application
- **API Development**: RESTful API for cart operations
- **Mobile App**: Cross-platform mobile interface

### Advanced Features
- **Payment Processing**: Integration with payment gateways
- **Recommendations**: AI-powered product recommendations
- **Analytics Dashboard**: Advanced reporting and visualizations
- **Multi-currency**: International currency support

### GUI Improvements
- **Themes**: Dark mode and custom themes
- **Animations**: Smooth transitions and visual effects
- **Drag & Drop**: Intuitive item management
- **Charts**: Visual analytics with charts and graphs

## 🛡️ Error Handling

### GUI Error Management
- **Startup Validation**: Dependency checking and module loading
- **Runtime Exceptions**: Graceful error recovery with user feedback
- **Input Validation**: Real-time validation with helpful messages
- **State Consistency**: Automatic UI updates and data synchronization

### User-Friendly Messages
- **Clear Error Descriptions**: Plain language error explanations
- **Action Guidance**: Suggestions for resolving issues
- **Progress Feedback**: Status updates for long-running operations
- **Confirmation Dialogs**: Prevent accidental destructive actions

## 📝 Code Quality Features

- **Type Safety**: Complete type annotations for better IDE support
- **Documentation**: Comprehensive docstrings and inline comments
- **Consistent Style**: Following PEP 8 Python style guidelines
- **Modular Structure**: Clear separation of concerns
- **Extensible Design**: Easy to add new features and components
- **Error Recovery**: Robust handling of edge cases and errors# Shopping Cart System

A comprehensive shopping cart system implemented in Python with clean architecture and extensive functionality.

## 📁 File Structure

```
shopping_cart_system/
├── item.py              # Item model and data validation
├── discount.py          # Discount system with multiple discount types
├── shopping_cart.py     # Main shopping cart functionality
├── cart_manager.py      # High-level cart management utilities
├── main.py             # Demo and usage examples
└── README.md           # This documentation
```

## 🧩 Components Overview

### `item.py` - Item Model
- **Purpose**: Defines the `Item` class representing products
- **Features**:
  - Data validation (price, name)
  - Clean string representations
  - Category organization
  - Optional descriptions
- **Key Classes**: `Item`

### `discount.py` - Discount System
- **Purpose**: Flexible discount system supporting multiple discount types
- **Features**:
  - Percentage discounts
  - Fixed amount discounts
  - Category-specific discounts
  - Minimum purchase requirements
  - Pre-defined common discounts
- **Key Classes**: `Discount`, `PercentageDiscount`, `FixedAmountDiscount`, `CategoryDiscount`, `MinimumPurchaseDiscount`

### `shopping_cart.py` - Core Cart Logic
- **Purpose**: Main shopping cart with item management and calculations
- **Features**:
  - Add/remove/update items
  - Quantity management
  - Discount application
  - Total calculations
  - Cart summary and validation
- **Key Classes**: `ShoppingCart`

### `cart_manager.py` - Management Utilities
- **Purpose**: High-level interface and utility functions
- **Features**:
  - Bulk operations
  - Discount code management
  - Search functionality
  - Receipt formatting
  - Cart validation
  - Data export/import
- **Key Classes**: `CartManager`

### `main.py` - Demonstrations
- **Purpose**: Shows how to use the system with practical examples
- **Features**:
  - Basic operations demo
  - Discount system demo
  - Advanced features showcase
  - Sample data creation

## 🚀 Quick Start

### Basic Usage

```python
from item import Item
from shopping_cart import ShoppingCart
from discount import PercentageDiscount

# Create items
laptop = Item("Gaming Laptop", 999.99, "electronics")
mouse = Item("Wireless Mouse", 29.99, "electronics")

# Create cart and add items
cart = ShoppingCart()
cart.add_item(laptop, 1)
cart.add_item(mouse, 2)

# Apply discount
discount = PercentageDiscount("Sale", 10)
cart.add_discount(discount)

# Calculate totals
print(f"Total: ${cart.calculate_total():.2f}")
```

### Using CartManager

```python
from cart_manager import CartManager

manager = CartManager()

# Apply discount by code
manager.apply_discount_by_code("WELCOME10")

# Get formatted receipt
print(manager.format_receipt())
```

## 🛠️ Features

### Core Functionality
- ✅ Add items with quantities
- ✅ Remove items (partial or complete)
- ✅ Update item quantities
- ✅ Calculate subtotals and totals
- ✅ Apply multiple discounts
- ✅ Clear cart contents

### Discount System
- ✅ Percentage discounts (e.g., 15% off)
- ✅ Fixed amount discounts (e.g., $20 off)
- ✅ Category-specific discounts
- ✅ Minimum purchase requirements
- ✅ Stackable discounts
- ✅ Pre-defined discount codes

### Advanced Features
- ✅ Item search by name
- ✅ Category-based organization
- ✅ Cart validation and warnings
- ✅ Formatted receipt generation
- ✅ Data export/import
- ✅ Bulk operations
- ✅ Statistics and summaries

## 💡 Usage Examples

### Adding Items

```python
# Single item
cart.add_item(Item("Book", 15.99, "books"), 1)

# Multiple quantities
cart.add_item(Item("Pen", 2.99, "office"), 5)

# Bulk adding
manager.add_items_bulk([
    (Item("Laptop", 999.99, "electronics"), 1),
    (Item("Mouse", 29.99, "electronics"), 2)
])
```

### Managing Discounts

```python
# Percentage discount
cart.add_discount(PercentageDiscount("Summer Sale", 15))

# Fixed amount discount
cart.add_discount(FixedAmountDiscount("Loyalty", 25.00))

# Category discount
cart.add_discount(CategoryDiscount("Electronics Sale", "electronics", 10))

# Using discount codes
manager.apply_discount_by_code("WELCOME10")
```

### Getting Information

```python
# Basic info
print(f"Items in cart: {len(cart)}")
print(f"Total items: {cart.get_total_items()}")
print(f"Is empty: {cart.is_empty()}")

# Financial summary
summary = cart.get_cart_summary()
print(f"Subtotal: ${summary['subtotal']:.2f}")
print(f"Discount: ${summary['discount']:.2f}")
print(f"Total: ${summary['total']:.2f}")
print(f"Savings: {summary['savings_percentage']:.1f}%")

# Category breakdown
for category, data in manager.get_category_totals().items():
    print(f"{category}: ${data['total']:.2f}")
```

## 🔧 Design Principles

### Clean Architecture
- **Separation of Concerns**: Each file has a specific responsibility
- **Single Responsibility**: Classes have one clear purpose
- **Dependency Injection**: Easy to test and extend

### Data Validation
- **Input Validation**: All inputs are validated
- **Error Handling**: Graceful error handling with meaningful messages
- **Type Hints**: Full type annotations for better code quality

### Extensibility
- **Abstract Base Classes**: Easy to add new discount types
- **Plugin Architecture**: New features can be added without modifying existing code
- **Configuration**: Pre-defined discounts and settings

### User Experience
- **Clear APIs**: Intuitive method names and signatures
- **Helpful Output**: Formatted receipts and summaries
- **Validation**: Warnings for unusual cart states

## 🧪 Testing the System

Run the main demonstration:

```bash
python main.py
```

This will execute all demo functions showing:
1. Basic cart operations
2. Discount system functionality
3. Cart manager features
4. Advanced capabilities

## 🎯 Learning Outcomes

This project teaches:

- **Object-Oriented Programming**: Classes, inheritance, polymorphism
- **Data Structures**: Lists, dictionaries, collections
- **Design Patterns**: Strategy pattern (discounts), Manager pattern
- **Error Handling**: Validation and exception management
- **Type System**: Type hints and data classes
- **Clean Code**: Documentation, naming, organization
- **Testing**: How to structure code for testability

## 🚀 Potential Extensions

- **Persistence**: Save/load carts to/from files or databases
- **Tax Calculation**: Add tax rates and calculations
- **Shipping**: Calculate shipping costs based on weight/location
- **User Accounts**: Multiple carts per user
- **Inventory Management**: Track stock levels
- **Payment Processing**: Integration with payment systems
- **Web Interface**: REST API or web frontend
- **Analytics**: Shopping patterns and recommendations

## 📝 Code Quality Features

- **Type Annotations**: Complete type hints throughout
- **Documentation**: Comprehensive docstrings
- **Error Handling**: Robust validation and error messages
- **Clean Structure**: Logical file organization
- **Consistent Style**: Following Python conventions
- **Extensible Design**: Easy to add new features