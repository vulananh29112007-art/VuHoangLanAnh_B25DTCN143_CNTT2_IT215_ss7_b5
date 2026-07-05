from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
#dùng JSON trả về 6 trường statusCode, message, data, error, timestamp, path
app = FastAPI()

orders_db = [
    {"id": 1, "code": "SP001", "status": "PENDING"},
    {"id": 2, "code": "SP002", "status": "DELIVERED"}
]

@app.delete("/orders/{order_id}")
def del_order(order_id):
    for value in orders_db:
        if value["id"] == order_id and value["status"] == "PENDING":
            orders_db.remove(value)
            return {
                "statusCode": 200,
                "message": "Xóa đơn hàng thành công",
                "data": value
                }
        
        if value["id"] == order_id and value["status"] == "DELIVERED":
            return {
                "statusCode": 400,
                "message": "Bad Request",
                "data": None
            }
    return {
        "statusCode": 404,
        "message": "Not Found",
        "data": None
    }
