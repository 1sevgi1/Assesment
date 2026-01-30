CREATE DATABASE IF NOT EXISTS testdb;
USE testdb;

-- Customers table with enhanced fields
CREATE TABLE IF NOT EXISTS customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE,
    favorite_drink VARCHAR(100),
    visit_count INT DEFAULT 0,
    member_since DATE,
    phone VARCHAR(20),
    loyalty_points INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Products/Menu items table
CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    category VARCHAR(100),
    price DECIMAL(10, 2) NOT NULL,
    description TEXT,
    in_stock BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Orders table to track customer purchases
CREATE TABLE IF NOT EXISTS orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    product_id INT,
    quantity INT DEFAULT 1,
    total_price DECIMAL(10, 2),
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(id) ON DELETE SET NULL,
    FOREIGN KEY (product_id) REFERENCES products(id) ON DELETE SET NULL
);

-- Insert sample customers
INSERT INTO customers (name, email, favorite_drink, visit_count, member_since, phone, loyalty_points) VALUES
('Alexandra Chen', 'alex.chen@email.com', 'Cappuccino', 47, '2023-03-15', '+1-555-0101', 235),
('Marcus Rodriguez', 'mrodriguez@mail.com', 'Espresso Macchiato', 89, '2022-11-08', '+1-555-0102', 445),
('Sofia Petrov', 'sofia.p@email.com', 'Vanilla Latte', 23, '2024-01-22', '+1-555-0103', 115),
('James O''Connor', 'james.oconnor@email.com', 'Cold Brew', 156, '2021-09-30', '+1-555-0104', 780),
('Yuki Tanaka', 'yuki.t@email.com', 'Matcha Green Tea Latte', 34, '2023-12-05', '+1-555-0105', 170);

-- Insert sample products
INSERT INTO products (name, category, price, description, in_stock) VALUES
('Cappuccino', 'Hot Coffee', 4.50, 'Rich espresso with steamed milk and foam', TRUE),
('Espresso Macchiato', 'Hot Coffee', 3.75, 'Strong espresso with a dollop of foam', TRUE),
('Vanilla Latte', 'Hot Coffee', 5.25, 'Smooth espresso with vanilla and steamed milk', TRUE),
('Cold Brew', 'Cold Coffee', 5.00, 'Smooth, cold-brewed coffee served over ice', TRUE),
('Matcha Green Tea Latte', 'Tea', 5.50, 'Premium matcha with steamed milk', TRUE),
('Chocolate Croissant', 'Pastry', 3.50, 'Buttery croissant with chocolate filling', TRUE),
('Blueberry Muffin', 'Pastry', 3.25, 'Fresh baked muffin with blueberries', TRUE),
('Iced Americano', 'Cold Coffee', 4.00, 'Espresso shots over ice with water', TRUE);

-- Insert sample orders
INSERT INTO orders (customer_id, product_id, quantity, total_price) VALUES
(1, 1, 2, 9.00),
(2, 2, 1, 3.75),
(3, 3, 1, 5.25),
(4, 4, 3, 15.00),
(5, 5, 1, 5.50),
(1, 6, 1, 3.50),
(2, 7, 2, 6.50);
