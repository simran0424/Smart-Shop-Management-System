''' Shop Management System '''

# Import required modules
from tkinter import *
from tkinter import messagebox, ttk
import mysql.connector

# Create window for application
root = Tk()
root.title("Smart Shop Management System")
root.geometry("650x350")
root.configure(bg="aliceblue")

# MySQL database connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_mysql_password",
        database="shop_management"
    )

# Create function to add new items
def db_insert_item(name, price, quantity):
    db = get_connection()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO products (name, price, quantity) VALUES (%s, %s, %s)",
        (name, price, quantity)
    )
    db.commit()
    cursor.close()
    db.close()

# Create function to delete items products using ID or name
def db_delete_item(value):
    db = get_connection()
    cursor = db.cursor()

    if value.isdigit():
        cursor.execute("DELETE FROM products WHERE id=%s", (int(value),))
    else:
        cursor.execute("DELETE FROM products WHERE name=%s", (value,))

    db.commit()
    deleted_rows = cursor.rowcount
    cursor.close()
    db.close()

    return deleted_rows

# Create function to view all items
def db_view_all_items():
    db = get_connection()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM products")
    records = cursor.fetchall()
    cursor.close()
    db.close()
    return records

# Create function to search using ID or name
def db_search_item(value):
    db = get_connection()
    cursor = db.cursor()

    if value.isdigit():
        cursor.execute("SELECT * FROM products WHERE id = %s", (int(value),))
    else:
        cursor.execute("SELECT * FROM products WHERE name LIKE %s", (f"%{value}%",))

    results = cursor.fetchall()
    cursor.close()
    db.close()
    return results

'''GUI functions'''
# function to clear all input fields
def gui_clear_fields():
    entry_name.delete(0, END)
    entry_price.delete(0, END)
    entry_quantity.delete(0, END)
    entry_search.delete(0, END)
    entry_delete.delete(0, END)

# GUI function to add new items
def gui_add_item():
    name = entry_name.get()
    price = entry_price.get()
    quantity = entry_quantity.get()

    if name == "" or price == "" or quantity == "":
        messagebox.showwarning("Input Error!", "All fields are required.")
        return

    try:
        price = float(price)
        quantity = int(quantity)

        if price<=0 or quantity<=0:
            messagebox.showerror("Invalid Input","Price and Quantity must be positive.")
            return
        
    except ValueError:
        messagebox.showerror(
            "Invalid Input","Price must be a number and Quantity must be an integer."
        )
        return
    

    db_insert_item(name, price, quantity)
    messagebox.showinfo("Success", "Product added successfully!")
    gui_clear_fields()

# GUI function to delete items
def gui_delete_item():
    value = entry_delete.get().strip()

    if value == "":
        messagebox.showwarning("Input Error", "Enter Product name to delete.")
        return
    
    deleted = db_delete_item(value)
    if deleted == 0:
        messagebox.showwarning("No matching product found.")
    else:
        messagebox.showinfo("Deleted", "Product deleted successfully!")
    
    gui_clear_fields()

# GUI function to show database 
def gui_show_database():
    window = Toplevel(root)
    window.title("Product Database")
    window.geometry("650x350")

    tree = ttk.Treeview(window, columns=("ID", "Name", "Price", "Quantity"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Name", text="Name")
    tree.heading("Price", text="Price")
    tree.heading("Quantity", text="Quantity")

    tree.column("ID", width=80, anchor=CENTER)
    tree.column("Name", width=100)
    tree.column("Price", width=100, anchor=CENTER)
    tree.column("Quantity", width=100, anchor=CENTER)

    tree.pack(fill=BOTH, expand=True)

    for row in db_view_all_items():
        tree.insert("", END, values=row)

# GUI function to search item
def gui_search_item():
    value = entry_search.get().strip()

    if value == "":
        messagebox.showwarning("Input Error", "Enter product name to search")
        return

    window = Toplevel(root)
    window.title("Search Results")
    window.geometry("700x400")

    tree = ttk.Treeview(window, columns=("ID", "Name", "Price", "Quantity"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Name", text="Name")
    tree.heading("Price", text="Price")
    tree.heading("Quantity", text="Quantity")

    tree.pack(fill=BOTH, expand=True)

    for row in db_search_item(value):
        tree.insert("", END, values=row)

# GUI function to exit app
def exit_app():
    if messagebox.askyesno("Exit", "Do you want to exit?"):
        root.destroy()

''' GUI Layout '''
# Create labels for products details
Label(root, text="SHOP MANAGEMENT SYSTEM",font=("Times New Roman", 28, "bold"),bg="aliceblue").grid(columnspan=10, pady=25)

# Label and Entry box for product name
Label(root, text="Product Name", font=("Times New Roman",12, "bold"),bg="aliceblue").grid(row=1, column=0, padx=10, pady=8)
entry_name = Entry(root, width=25)
entry_name.grid(row=1, column=1)

# Label and Entry box for price
Label(root, text="Price", font=("Times New Roman", 12, "bold"),bg="aliceblue").grid(row=2, column=0, padx=10, pady=8)
entry_price = Entry(root, width=25)
entry_price.grid(row=2, column=1)

# Label and Entry box for quantity
Label(root, text="Quantity", font=("Times New Roman", 12, "bold"),bg="aliceblue").grid(row=3, column=0, padx=10, pady=8)
entry_quantity = Entry(root, width=25)
entry_quantity.grid(row=3, column=1)

# Label and Entry box search or delete
Label(root, text="Search (ID or Product Name)", font=("Times New Roman", 12, "bold"),bg="aliceblue").grid(row=1, column=2, padx =10, pady=8)
entry_search = Entry(root, width=25)
entry_search.grid(row=1, column=3)

# Label and Entry box search or delete
Label(root, text="Delete (ID or Product Name)", font=("Times New Roman", 12, "bold"),bg="aliceblue").grid(row=2, column=2, padx =10, pady=8)
entry_delete = Entry(root, width=25)
entry_delete.grid(row=2, column=3)

# Button to Add, Delete, View and Search Item
Button(root, text="ADD ITEM", width=20, bg="royalblue", fg="white", command=gui_add_item).grid(row=4, column=1, pady=15)
Button(root, text="DELETE ITEM", width=20, bg="royalblue", fg="white", command=gui_delete_item).grid(row=4, column=2)
Button(root, text="SEARCH ITEM", width=20, bg="royalblue", fg="white", command=gui_search_item).grid(row=4, column=3)
Button(root, text="VIEW DATABASE", width=20, bg="royalblue", fg="white", command=gui_show_database).grid(row=5, column=1)

# Button to clear all input fields
Button(root, text="CLEAR", width=20, bg="gray", fg="white", command=gui_clear_fields).grid(row=5, column=2)

# Button to exit window application
Button(root, text="EXIT", width=20, bg="firebrick", fg="white", command=exit_app).grid(row=5, column=3)

# Start application
root.mainloop()
