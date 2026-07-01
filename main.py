from fastapi import FastAPI
from typing import Dict, Any
from enum import Enum
# from pydantic import BaseModel, Field


class Status(str, Enum):
    pending = "pending",
    paid = "paid",
    cancelled = "cancelled"


app = FastAPI()


orders: list[dict[str, Any]] = [
    {"id": 1, "customer_name": "Nguyễn Văn An",
        "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường",
        "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung",
        "total": 320000, "status": "pending"}
]


@app.get("/orders/status/{status}")
def get_orders_by_status(status: Status) -> Dict[str, Any] | str:

    filter_by_status = [o for o in orders if o.get("status") == status]

    if not filter_by_status:
        return f"Không có sản phẩm nào có trạng thái là :{status}"

    return {
        "message": f"SP có trạng thái {status}",
        "data": filter_by_status
    }

# endpoint hiện tại k có path parameter
# path parameter trong bài này là trạng thái
# status nhận giá trị pending
# vì chưa có logic xử lí dữ liệu
# dòng return orders
