import random

# Class used to represent one item in the inventory
class InventoryItem:
    # Constructor method used to create a new inventory item
    def __init__(self, item_id, name, quantity, reorder_level):
        self.item_id = item_id              # Unique ID for the item
        self.name = name                    # Name of the item
        self.quantity = quantity            # Current stock quantity
        self.reorder_level = reorder_level  # Minimum stock level before reorder is needed

    # Method to check if the item needs to be reordered
    def needs_reorder(self):
        return self.quantity < self.reorder_level


# Class used to manage the full inventory system
class Inventory:
    # Constructor method used to create an empty inventory
    def __init__(self):
        self.items = {}  # Dictionary stores items using item_id as the key

    # Method to add a new item to the inventory
    def add_item(self, item):
        self.items[item.item_id] = item  # Adds the item to the dictionary

    # Method to update the stock level of an item
    def update_stock(self, item_id, amount):
        # Check if the item exists in the dictionary
        if item_id in self.items:
            # Add the amount to the current quantity
            self.items[item_id].quantity += amount

            # Prevent the stock quantity from becoming negative
            if self.items[item_id].quantity < 0:
                self.items[item_id].quantity = 0
        else:
            # Message shown if the item ID does not exist
            print("Item not found.")

    # Method to return all items that are below their reorder level
    def get_reorder_items(self):
        reorder_items = []  # List to store items that need reordering

        # Loop through every item in the inventory
        for item in self.items.values():
            # Check if the item quantity is below the reorder level
            if item.needs_reorder():
                reorder_items.append(item)

        return reorder_items

    # Method to automatically reorder items that are below the threshold
    def reorder_items(self):
        # Loop through every item in the inventory
        for item in self.items.values():
            # Check if the item needs to be reordered
            if item.needs_reorder():
                print("Reordering:", item.name)

                # Restock the item back up to its reorder level
                item.quantity = item.reorder_level

    # Method to display a sorted inventory report
    def display_report(self):
        # Sort items by quantity from lowest to highest
        sorted_items = sorted(
            self.items.values(),
            key=lambda item: item.quantity
        )

        print("\nInventory Report")

        # Display each item's name, quantity, and reorder level
        for item in sorted_items:
            print(
                item.name,
                "| Quantity:", item.quantity,
                "| Reorder Level:", item.reorder_level
            )


# Create an Inventory object
inventory = Inventory()

# Add inventory items to the system and randomises it
inventory.add_item(InventoryItem("I001", "Laptop", random.randint(0, 15), 3))
inventory.add_item(InventoryItem("I002", "Mouse", random.randint(0, 15), 10))
inventory.add_item(InventoryItem("I003", "Keyboard", random.randint(0, 15), 5))
inventory.add_item(InventoryItem("I004", "Monitor", random.randint(0, 15), 4))
inventory.add_item(InventoryItem("I005", "USB Cable", random.randint(0, 15), 6))

# Randomly choose an item
item_id = random.choice(list(inventory.items.keys()))

# Randomly add or remove stock
change = random.randint(-5, 5)

inventory.update_stock(item_id, change)

#Shows the inventory before reordering
inventory.display_report()

#Shows items that need to be reordered
print("\nItems needing reorder:")
for item in inventory.get_reorder_items():
    print(item.name)

#Automatically reorder items below the reorder threshold
print("\nAutomatic Reordering:")
inventory.reorder_items()

#Display the inventory after reordering
inventory.display_report()