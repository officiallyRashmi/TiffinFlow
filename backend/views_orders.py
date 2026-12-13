
from database import get_connection

connection = get_connection()
cursor = connection.cursor()

cursor.execute("SELECT * FROM orders")

orders = cursor.fetchall()

for order in orders:
    print(dict(order))

connection.close()
