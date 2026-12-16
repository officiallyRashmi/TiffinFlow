
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from datetime import datetime, time
from zoneinfo import ZoneInfo
from database import get_connection, create_table

app = FastAPI(title="TiffinFlow API")


@app.on_event("startup")
def startup():
    create_table()


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://tiffinflow-t4m6.netlify.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Welcome to TiffinFlow!"}


@app.get("/orders")
def get_orders():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM orders ORDER BY rowid DESC")

    orders = cursor.fetchall()

    connection.close()

    return [dict(order) for order in orders]


@app.get("/kitchen-totals")
def get_kitchen_totals():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            kitchen,
            SUM(veg_quantity) AS total_veg,
            SUM(nonveg_quantity) AS total_nonveg,
            SUM(COALESCE(jain_quantity, 0)) AS total_jain,
            SUM(
                veg_quantity +
                nonveg_quantity +
                COALESCE(jain_quantity, 0)
            ) AS total_boxes
        FROM orders
        WHERE status = 'Accepted'
        GROUP BY kitchen
    """)

    results = cursor.fetchall()

    connection.close()

    return [dict(row) for row in results]


class Order(BaseModel):
    office_name: str
    kitchen: str
    veg_quantity: int = Field(ge=0)
    nonveg_quantity: int = Field(ge=0)
    jain_quantity: int = Field(default=0, ge=0)


def determine_order_status(current_time):
    if current_time <= time(10, 0):
        return "Accepted"
    return "Rejected"


@app.post("/orders")
def place_order(order: Order):

    if (
        order.veg_quantity == 0
        and order.nonveg_quantity == 0
        and order.jain_quantity == 0
    ):
        raise HTTPException(
            status_code=400,
            detail="Please order at least one lunch box."
        )

    connection = get_connection()
    cursor = connection.cursor()

    try:
        now = datetime.now(ZoneInfo("Asia/Kolkata"))
        order_time = now.strftime("%H:%M")

        status = determine_order_status(
            now.time().replace(tzinfo=None)
        )

        if status == "Accepted":
            message = "Order placed successfully!"
        else:
            message = "Order rejected. The 10 AM cutoff has passed."

        cursor.execute("""
            INSERT INTO orders
            (
                office_name,
                kitchen,
                veg_quantity,
                nonveg_quantity,
                jain_quantity,
                order_time,
                status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            order.office_name,
            order.kitchen,
            order.veg_quantity,
            order.nonveg_quantity,
            order.jain_quantity,
            order_time,
            status
        ))

        connection.commit()

        return {
            "message": message,
            "office_name": order.office_name,
            "order_time": order_time,
            "status": status,
            "veg_quantity": order.veg_quantity,
            "nonveg_quantity": order.nonveg_quantity,
            "jain_quantity": order.jain_quantity,
            "total_boxes": (
                order.veg_quantity +
                order.nonveg_quantity +
                order.jain_quantity
            )
        }

    finally:
        connection.close()
