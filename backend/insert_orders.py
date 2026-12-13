
from database import get_connection

connection = get_connection()
cursor = connection.cursor()

cursor.executemany("""
    INSERT INTO orders
    (office_name, kitchen, veg_quantity, nonveg_quantity, order_time, status)
    VALUES (?, ?, ?, ?, ?, ?)
""",[ (
    "Hebbal Software Office",
    "Kitchen 1",
    40,
    20,
    "09:12",
    "Accepted"
),
(
    "Rashmi's Office",
    "Kitchen 2",
    30,
    10,
    "09:15",
    "Accepted"
)])

connection.commit()

print("Order inserted successfully!")

connection.close()
