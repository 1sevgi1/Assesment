"""
Coffee Shop Management System
A comprehensive application for managing customers, products, and orders
Connects to MySQL database and provides interactive menu system
"""
import time
import mysql.connector
from mysql.connector import Error
from datetime import datetime

class CoffeeShopDB:
    def __init__(self):
        self.connection = None
    
    def connect(self):
        """Establish connection to the database with retry logic"""
        max_retries = 20
        retry_count = 0
        
        print("🔄 Attempting to connect to the database...")
        
        while self.connection is None and retry_count < max_retries:
            try:
                self.connection = mysql.connector.connect(
                    host="db",
                    user="root",
                    password="rootpassword",
                    database="testdb"
                )
                print("✅ Successfully connected to MySQL database!\n")
                return True
                
            except Error as e:
                retry_count += 1
                print(f"⏳ Connection attempt {retry_count}: Database not ready yet...")
                time.sleep(5)
        
        if self.connection is None:
            print("❌ Could not connect to database after multiple attempts")
            return False
        return True
    
    def close(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
    
    def display_customers(self):
        """Display all customers with detailed information"""
        try:
            cursor = self.connection.cursor()
            query = """
                SELECT id, name, email, favorite_drink, visit_count, 
                       member_since, phone, loyalty_points 
                FROM customers 
                ORDER BY visit_count DESC
            """
            cursor.execute(query)
            customers = cursor.fetchall()
            
            if not customers:
                print("\n📭 No customers found in the database.\n")
                return
            
            print("\n" + "=" * 90)
            print("☕ COFFEE SHOP CUSTOMER DATABASE")
            print("=" * 90)
            print(f"Total customers: {len(customers)}\n")
            
            for customer in customers:
                cid, name, email, drink, visits, join_date, phone, points = customer
                print(f"ID: {cid}")
                print(f"  👤 Name: {name}")
                print(f"  📧 Email: {email}")
                print(f"  ☕ Favorite Drink: {drink}")
                print(f"  📞 Phone: {phone or 'N/A'}")
                print(f"  🎯 Visits: {visits} | ⭐ Loyalty Points: {points}")
                print(f"  📅 Member Since: {join_date}")
                print("-" * 90)
            
            cursor.close()
            
        except Error as e:
            print(f"❌ Error fetching customers: {e}\n")
    
    def display_products(self):
        """Display all products in the menu"""
        try:
            cursor = self.connection.cursor()
            query = """
                SELECT id, name, category, price, description, in_stock 
                FROM products 
                ORDER BY category, name
            """
            cursor.execute(query)
            products = cursor.fetchall()
            
            if not products:
                print("\n📭 No products found in the database.\n")
                return
            
            print("\n" + "=" * 90)
            print("📋 MENU & PRODUCTS")
            print("=" * 90)
            
            current_category = None
            for product in products:
                pid, name, category, price, description, in_stock = product
                
                if category != current_category:
                    current_category = category
                    print(f"\n📁 {category}:")
                
                status = "✅ In Stock" if in_stock else "❌ Out of Stock"
                print(f"  [{pid}] {name} - ${price:.2f} - {status}")
                print(f"      {description}")
            
            cursor.close()
            
        except Error as e:
            print(f"❌ Error fetching products: {e}\n")
    
    def display_orders(self):
        """Display all orders with customer and product details"""
        try:
            cursor = self.connection.cursor()
            query = """
                SELECT o.id, c.name, p.name, o.quantity, o.total_price, o.order_date
                FROM orders o
                LEFT JOIN customers c ON o.customer_id = c.id
                LEFT JOIN products p ON o.product_id = p.id
                ORDER BY o.order_date DESC
            """
            cursor.execute(query)
            orders = cursor.fetchall()
            
            if not orders:
                print("\n📭 No orders found in the database.\n")
                return
            
            print("\n" + "=" * 90)
            print("🛒 ORDER HISTORY")
            print("=" * 90)
            
            total_revenue = 0
            for order in orders:
                oid, customer_name, product_name, quantity, total, order_date = order
                total_revenue += float(total)
                print(f"Order #{oid}")
                print(f"  Customer: {customer_name or 'Unknown'}")
                print(f"  Product: {product_name or 'Unknown'}")
                print(f"  Quantity: {quantity} | Total: ${total:.2f}")
                print(f"  Date: {order_date}")
                print("-" * 90)
            
            print(f"\n💰 Total Revenue: ${total_revenue:.2f}\n")
            cursor.close()
            
        except Error as e:
            print(f"❌ Error fetching orders: {e}\n")
    
    def add_customer(self):
        """Add a new customer to the database"""
        try:
            print("\n➕ ADD NEW CUSTOMER")
            print("-" * 90)
            name = input("Enter customer name: ").strip()
            email = input("Enter email: ").strip()
            favorite_drink = input("Enter favorite drink: ").strip()
            phone = input("Enter phone (optional): ").strip() or None
            
            cursor = self.connection.cursor()
            query = """
                INSERT INTO customers (name, email, favorite_drink, phone, member_since)
                VALUES (%s, %s, %s, %s, %s)
            """
            cursor.execute(query, (name, email, favorite_drink, phone, datetime.now().date()))
            self.connection.commit()
            
            print(f"✅ Customer '{name}' added successfully!\n")
            cursor.close()
            
        except Error as e:
            print(f"❌ Error adding customer: {e}\n")
            if self.connection:
                self.connection.rollback()
    
    def update_customer_visits(self):
        """Update customer visit count"""
        try:
            self.display_customers()
            customer_id = input("\nEnter customer ID to update visits: ").strip()
            visits = input("Enter new visit count: ").strip()
            
            cursor = self.connection.cursor()
            query = "UPDATE customers SET visit_count = %s WHERE id = %s"
            cursor.execute(query, (int(visits), int(customer_id)))
            self.connection.commit()
            
            print(f"✅ Customer visits updated successfully!\n")
            cursor.close()
            
        except (Error, ValueError) as e:
            print(f"❌ Error updating customer: {e}\n")
            if self.connection:
                self.connection.rollback()
    
    def show_statistics(self):
        """Display comprehensive statistics"""
        cursor = None
        try:
            # Verify connection is still alive
            if not self.connection or not self.connection.is_connected():
                print("❌ Database connection is not available.\n")
                return
            
            cursor = self.connection.cursor()
            
            # Customer stats - handle None values safely
            cursor.execute("SELECT COUNT(*), SUM(visit_count), AVG(visit_count), SUM(loyalty_points) FROM customers")
            cust_stats = cursor.fetchone()
            if cust_stats:
                total_customers = cust_stats[0] if cust_stats[0] is not None else 0
                total_visits = cust_stats[1] if cust_stats[1] is not None else 0
                avg_visits = float(cust_stats[2]) if cust_stats[2] is not None else 0.0
                total_points = cust_stats[3] if cust_stats[3] is not None else 0
            else:
                total_customers = total_visits = total_points = 0
                avg_visits = 0.0
            
            # Product stats
            cursor.execute("SELECT COUNT(*), AVG(price) FROM products WHERE in_stock = TRUE")
            prod_stats = cursor.fetchone()
            if prod_stats:
                total_products = prod_stats[0] if prod_stats[0] is not None else 0
                avg_price = float(prod_stats[1]) if prod_stats[1] is not None else 0.0
            else:
                total_products = 0
                avg_price = 0.0
            
            # Order stats
            cursor.execute("SELECT COUNT(*), SUM(total_price) FROM orders")
            order_stats = cursor.fetchone()
            if order_stats:
                total_orders = order_stats[0] if order_stats[0] is not None else 0
                total_revenue = float(order_stats[1]) if order_stats[1] is not None else 0.0
            else:
                total_orders = 0
                total_revenue = 0.0
            
            print("\n" + "=" * 90)
            print("📊 SYSTEM STATISTICS")
            print("=" * 90)
            print(f"\n👥 CUSTOMERS:")
            print(f"   Total customers: {total_customers}")
            print(f"   Combined visits: {total_visits}")
            print(f"   Average visits: {avg_visits:.1f}")
            print(f"   Total loyalty points: {total_points}")
            
            print(f"\n📦 PRODUCTS:")
            print(f"   Products in stock: {total_products}")
            print(f"   Average price: ${avg_price:.2f}")
            
            print(f"\n🛒 ORDERS:")
            print(f"   Total orders: {total_orders}")
            print(f"   Total revenue: ${total_revenue:.2f}")
            print("=" * 90 + "\n")
            
        except Error as e:
            print(f"❌ Database error in statistics: {e}\n")
        except Exception as e:
            print(f"❌ Unexpected error in statistics: {e}\n")
            import traceback
            traceback.print_exc()
        finally:
            if cursor:
                try:
                    cursor.close()
                except:
                    pass

def display_menu():
    """Display the main menu"""
    print("\n" + "=" * 90)
    print("☕ COFFEE SHOP MANAGEMENT SYSTEM")
    print("=" * 90)
    print("1. View All Customers")
    print("2. View All Products")
    print("3. View All Orders")
    print("4. Add New Customer")
    print("5. Update Customer Visits")
    print("6. View Statistics")
    print("7. Exit")
    print("=" * 90)

def main():
    """Main application loop"""
    db = CoffeeShopDB()
    
    # Connect to database
    if not db.connect():
        return
    
    try:
        while True:
            try:
                display_menu()
                choice = input("Enter your choice (1-7): ").strip()
                
                if choice == "1":
                    db.display_customers()
                elif choice == "2":
                    db.display_products()
                elif choice == "3":
                    db.display_orders()
                elif choice == "4":
                    db.add_customer()
                elif choice == "5":
                    db.update_customer_visits()
                elif choice == "6":
                    try:
                        # Check connection before using it
                        if db.connection and not db.connection.is_connected():
                            print("❌ Database connection lost. Attempting to reconnect...\n")
                            if not db.connect():
                                print("❌ Could not reconnect to database.\n")
                                continue
                        db.show_statistics()
                    except Exception as e:
                        print(f"❌ Error in statistics: {e}\n")
                        import traceback
                        traceback.print_exc()
                elif choice == "7":
                    print("\n👋 Thank you for using Coffee Shop Management System!")
                    print("Shutting down...\n")
                    break
                else:
                    print("\n❌ Invalid choice. Please enter a number between 1-7.\n")
                
                # Small pause for better UX
                time.sleep(0.5)
                
            except EOFError:
                # Handle EOF (end of input stream) gracefully
                print("\n\n👋 Input stream closed. Goodbye!\n")
                break
            except Exception as e:
                # Catch any other unexpected errors and continue the loop
                print(f"\n❌ An error occurred: {e}\n")
                print("Returning to menu...\n")
                time.sleep(1)
                continue
    
    except KeyboardInterrupt:
        print("\n\n👋 Application interrupted. Goodbye!\n")
    finally:
        db.close()

if __name__ == "__main__":
    main()
