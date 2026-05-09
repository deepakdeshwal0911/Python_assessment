"""Q9. Develop a dictionary-based inventory management system where users can add products, update quantity,
search products, and display low-stock items."""
class Inventory:
    def __init__(self):
        self.products = {}

    def add_product(self, name, quantity):
        if name in self.products:
            self.products[name] += quantity
        else:
            self.products[name] = quantity

    def update_quantity(self, name, quantity):
        if name in self.products:
            self.products[name] = quantity
        else:
            print("Product not found.")

    def search_product(self, name):
        if name in self.products:
            print(f"Product: {name}, Quantity: {self.products[name]}")
        else:
            print("Product not found.")

    def display_low_stock(self, threshold):
        low_stock_items = {name: qty for name, qty in self.products.items() if qty < threshold}
        if low_stock_items:
            print("Low Stock Items:")
            for name, qty in low_stock_items.items():
                print(f"{name}: {qty}")
        else:
            print("No low stock items.")


# Example usage
inventory = Inventory()
inventory.add_product("Apples", 50)
inventory.add_product("Bananas", 30)
inventory.update_quantity("Apples", 20)
inventory.search_product("Apples")
inventory.display_low_stock(25)
"""Output:
Product: Apples, Quantity: 20
Low Stock Items:
Bananas: 30
"""
