import tkinter  as tk
from tkinter import messagebox
import json
import os

# File name for data storage
DATA_FILE = "inventory.json" # This will store all inventory data

# Load inventory data from file
def load_inventory():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            messagebox.showerror("Error", "Failed to load inventory data. File may be corrupted.")
            return []
    else:
        return []
    
# Save inventory data to file
def save_inventory():
    with open(DATA_FILE, "w") as file:
        json.dump(inventory, file, indent=4)

# Add item function
def add_item():
    name = entry_name.get().strip() # Get and clean item name
    quantity = entry_quantity.get().strip() # Get and clean quantity
    price = entry_price.get().strip() # Get and clean price

    # Validate inputs
    if not name or not quantity.isdigit() or not price.replace('.', '', 1).isdigit():
        messagebox.showerror("Enter", "Please enter valid Name, Quantity and Price.")
        return
    
    # Convert quantity to int and price to float
    quantity = int(quantity)
    price = float(price)

    # Append to inventory list
    inventory.append({"name": name, "quantity": quantity, "price": price})
    save_inventory()
    refresh_listbox()
    clear_entries()

# Delete selected items
def delete_item():
    selected_index = listbox.curselection()
    if not selected_index:
        messagebox.showerror("Error", "Please select an item to delete.")
        return
    confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this item?")
    if confirm:
        inventory.pop(selected_index[0])
        save_inventory()
        refresh_listbox()


def refresh_listbox():
    listbox.delete(0, tk.END) # Clear all items in listbox
    for item in inventory: # Loop through inventory
        listbox.insert(tk.END, f"{item['name']} - Qty: {item['quantity']} - Price: ${item['price']:.2f}")

# Clear input fields
def clear_entries():
    entry_name.delete(0, tk.END)
    entry_quantity.delete(0, tk.END)
    entry_price.delete(0, tk.END)

# Main tkinter window
root = tk.Tk() # Create main window
root.title("Inventory Management System") # Set window title
root.geometry("500x400") # Set window size

# Input labels and fields
tk.Label(root, text="Item Name:").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Quantity:").pack()
entry_quantity = tk.Entry(root)
entry_quantity.pack()

tk.Label(root, text="Price:").pack()
entry_price = tk.Entry(root)
entry_price.pack()

# Buttons
tk.Button(root, text="Add Item", command=add_item).pack(pady=5)
tk.Button(root, text="Delete Selected", command=delete_item).pack(pady=5)

# Listbox
listbox = tk.Listbox(root, height=10, width=50)
listbox.pack(pady=10)

# Load data and refresh inventory
inventory =  load_inventory()# Load saved data into memory
refresh_listbox() # Display loaded data

# Start GUI loop
root.mainloop()
