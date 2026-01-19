# Smart Shop Management System

A simple desktop-based Shop Management System built using Python, Tkinter, and MySQL.

## Features
- Add products with name, price, and quantity  
- Delete products using ID or name  
- Search products by ID or name  
- View all products in a table format  
- Input validation and user-friendly messages  

## Technologies Used
- Python  
- Tkinter (GUI)  
- MySQL  

## How to Run
1. Create a MySQL database named `shop_management` with a `products` table  
2. Update MySQL credentials in the code  
3. Run:
   ```bash
   python file_name.py

## Database Structure

### Database Name
```sql
shop_management

Table: products
CREATE TABLE products (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    price FLOAT NOT NULL,
    quantity INT NOT NULL
);

🖥️ Application Workflow
➕ Add Product

Enter product name, price, and quantity
Price must be numeric and quantity must be an integer
Both values must be positive

❌ Delete Product
Delete using Product ID or Product Name
Shows warning if product does not exist

🔍 Search Product
Search by ID or partial name
Results displayed in a table

📋 View Database
Displays all products in a structured table format

## Future Enhancements
User login & authentication
Update product details
Sales & billing module
Export data to Excel/PDF
Stock alert notifications