class InventoryItem:
    def __init__(self, item_id, name, quantity, reorder_level):
        self.item_id = item_id
        self.name = name
        self.quantity = quantity
        self.reorder_level = reorder_level

    def needs_reorder(self):
        return self.quantity < self.reorder_level


class Inventory:
    def __init__(self):
        self.items = {}

    def add_item(self, item):
        self.items[item.item_id] = item

    def update_stock(self, item_id, amount):
        if item_id in self.items:
            self.items[item_id].quantity += amount
        else:
            print("Item not found.")

    def get_reorder_items(self):
        reorder_items = []

        for item in self.items.values():
            if item.needs_reorder():
                reorder_items.append(item)

        return reorder_items

    def display_report(self):
        sorted_items = sorted(
            self.items.values(),
            key=lambda item: item.quantity
        )

        print("\nInventory Report")
        for item in sorted_items:
            print(item.name, "| Quantity:", item.quantity)


inventory = Inventory()

inventory.add_item(InventoryItem("I001", "Laptop", 5, 3))
inventory.add_item(InventoryItem("I002", "Mouse", 2, 10))
inventory.add_item(InventoryItem("I003", "Keyboard", 8, 5))

inventory.update_stock("I001", -3)
inventory.display_report()

print("\nItems needing reorder:")
for item in inventory.get_reorder_items():
    print(item.name)