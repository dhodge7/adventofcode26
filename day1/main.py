
def count_inventory():
    inventory = {}
    with open("inventory.txt", "r") as file:
        for line in file:
            item = line.strip()
            if item not in inventory:
                inventory[item] = 1
            else:
                inventory[item] = inventory[item] + 1
    return dict(sorted(inventory.items(), key=lambda x: x[1], reverse=True))

    

def main():
    print("Reading inventory...")
    inventory = count_inventory()
    for item, count in inventory.items():
        print(f"{item}: {count}")
    
    print("Top 3 items:")
    top3 = 1
    for i, (item, count) in enumerate(inventory.items(), start=1):
        if i > 3:
            break
        top3 = top3 * int(item)
        print(f"{i}. {item}: {count}")
    print (f"Product of top 3 items: {top3}")

    bottom3 = 1
    print("Bottom 3 items:")
    for i, (item, count) in enumerate(reversed(list(inventory.items())), start=1):
        if i > 3:
            break
        bottom3 = bottom3 * int(item)
        print(f"{i}. {item}: {count}")
    print(f"Product of bottom 3 items: {bottom3}")


if __name__ == "__main__":
    main()