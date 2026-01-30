☕ Coffee Shop Management System (Docker Project)

A small Python program that connects to a MySQL database using Docker and Docker Compose.
You can view customers, products, orders, and manage basic data through a simple menu.

✅ What You Need

Docker Desktop installed and running

(Windows) WSL2 enabled and updated

▶️ How to Run
docker-compose up --build


If everything works, you’ll see a menu and can type numbers (1–7).

❗ If You Can’t Type in the Menu (Windows)

Try one of these:

Option 1 – Command Prompt

Open cmd

Run:

docker-compose up


Option 2 – Windows Terminal

Open Windows Terminal

Run:

docker-compose up


Option 3 – Docker Desktop Exec

Run:

docker-compose up -d


Open Docker Desktop → Containers → app container → Exec

Run:

python -u app.py


Docker Desktop logs window is read-only — you can’t type there.

📋 Menu Options

View Customers

View Products

View Orders

Add Customer

Update Customer Visits

View Statistics

Exit

⏹️ Stop the Program

Press:

Ctrl + C


Then run:

docker-compose down

📁 Project Structure
Assesment/
├── app/        # Python app
├── db/         # MySQL setup
├── docker-compose.yml
└── README.md

🗄️ Database

Tables:

customers

products

orders

Includes sample data automatically.

🛠 Useful Commands
docker ps
docker-compose up
docker-compose down
docker-compose logs app
docker-compose logs db

🧰 Tech Stack

Python 3.9

MySQL 5.7

Docker & Docker Compose

🎓 Purpose

Educational project for learning Docker with a simple database-driven application.
