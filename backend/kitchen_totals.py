
from database import get_connection

connection = get_connection()
cursor = connection.cursor()

cursor.execute("""
    SELECT
        kitchen,
        SUM(veg_quantity) AS total_veg,
        SUM(nonveg_quantity) AS total_nonveg
    FROM orders
    WHERE status = 'Accepted'
    GROUP BY kitchen
""")

results = cursor.fetchall()

print("KITCHEN-WISE LUNCH TOTALS")

for row in results:
    print(dict(row))

connection.close()
