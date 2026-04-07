import json
from pathlib import Path
from rich import print

SAVE_FILE = Path("save.json")

DEFAULT_DATA = {
    "coins": 0,
    "inventory": []
}

# SAVE SYSTEM
def load_data():
    if not SAVE_FILE.exists():
        save_data(DEFAULT_DATA)
        return DEFAULT_DATA.copy()

    with open(SAVE_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(SAVE_FILE, "w") as f:
        json.dump(data, f, indent=4)

# COINS
def get_coins():
    return load_data()["coins"]

def add_coins(amount):
    data = load_data()
    data["coins"] += amount
    save_data(data)

def spend_coins(amount):
    data = load_data()
    if data["coins"] >= amount:
        data["coins"] -= amount
        save_data(data)
        return True
    return False

# INVENTORY
def get_inventory():
    return load_data()["inventory"]

def add_item(item):
    data = load_data()
    data["inventory"].append(item)
    save_data(data)

def remove_item(item):
    data = load_data()
    if item in data["inventory"]:
        data["inventory"].remove(item)
        save_data(data)

# SHOP UI
SHOP_ITEMS = {
    "1": {"name": "Second Chance", "cost": 20},
    "2": {"name": "Loaded Dice", "cost": 15},
    "3": {"name": "Lucky Charm", "cost": 10}
}

def show_shop():
    while True:
        data = load_data()
        print("\n[bold magenta]--- Devil's Shop ---[/bold magenta]")
        print(f"[yellow]Your Coins: {data['coins']}[/yellow]\n")

        for key, item in SHOP_ITEMS.items():
            print(f"{key}. {item['name']} ({item['cost']} coins)")

        print("0. Exit")

        choice = input("\nChoose an item: ")

        if choice == "0":
            break

        if choice in SHOP_ITEMS:
            item = SHOP_ITEMS[choice]

            if spend_coins(item["cost"]):
                add_item(item["name"])
                print(f"[green]You bought {item['name']}[/green]")
            else:
                print("[red]Not enough coins[/red]")
        else:
            print("[white]Invalid choice[/white]")

# ITEM HELPERS (NO GAME LOGIC)
def has_item(item_name):
    return item_name in get_inventory()

def consume_item(item_name):
    remove_item(item_name)