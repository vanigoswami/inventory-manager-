import json

book_to_add = {
    "title": "Atomic Habits", 
    "author": "James Clear", 
    "price": 14.99, 
    "in_stock": True
}

def handle_inventory():
    # --- Task 1: Read the inventory ---
    try:
        with open('inventory.json', 'r') as f:
            book_list = json.load(f)
        
        print(f"Task 1: Total books currently in file: {len(book_list)}")
        
    except FileNotFoundError:
        print("Error: inventory.json not found. Please ensure the file exists.")
        return

    # --- Task 2: Update and save ---
    book_list.append(book_to_add)

    with open('inventory.json', 'w') as f:
        json.dump(book_list, f, indent=4)
    
    print("Task 2: 'Atomic Habits' added and inventory.json updated successfully.")

    # --- Task 3: Display the inventory ---
    print("\nTask 3: Final Inventory List:")
    
    with open('inventory.json', 'r') as f:
        updated_list = json.load(f)

    for item in updated_list:
        print(f"Title: {item['title']} | Author: {item['author']} | Price: ${item['price']:.2f}")

if __name__ == "__main__":
    handle_inventory()
