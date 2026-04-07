inventory = {}

def add_item(name, price, quantity):
    inventory[name] = {"price": price, "quantity": quantity}

def update_item(name, price=None, quantity=None):
    if name in inventory:
        if price is not None:
            inventory[name]["price"] = price
        if quantity is not None:
            inventory[name]["quantity"] = quantity

def remove_item(name):
    if name in inventory:
        del inventory[name]

add_item("Laptop", 80000, 5)
add_item("Phone", 30000, 10)

update_item("Laptop", quantity=7)
remove_item("Phone")

print(inventory)

  

    
