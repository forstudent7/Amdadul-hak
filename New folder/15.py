inventory = {
    "Apple": 20,
    "Mango": 30,
    "Banana": 50
}

print("Fruit Inventory")

for fruit, quantity in inventory.items():
    print(fruit, ":", quantity)

inventory["Orange"] = 25

print("Updated Inventory")

for fruit, quantity in inventory.items():
    print(fruit, ":", quantity)