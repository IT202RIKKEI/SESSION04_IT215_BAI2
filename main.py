from fastapi import FastAPI
from typing import Dict, Any, List
from enum import Enum

# =====================================================================
# 1. ĐỊNH NGHĨA ENUM (Sửa lỗi Trailing Commas - Xóa bỏ toàn bộ dấu phẩy dư)
# =====================================================================


class Status(str, Enum):
    pending = "pending"
    paid = "paid"
    cancelled = "cancelled"


app = FastAPI(
    title="Hệ thống Quản lý Đơn hàng - Lớp PTIT",
    version="1.0.0"
)

# Mock Database giữ nguyên
orders: List[Dict[str, Any]] = [
    {"id": 1, "customer_name": "Nguyễn Văn An",
        "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường",
        "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung",
        "total": 320000, "status": "pending"}
]

# =====================================================================
# 2. API ENDPOINT: Lọc đơn hàng theo Trạng thái
# =====================================================================
# Ghi chú lý thuyết giải thích đúng:
# -> Endpoint này CÓ sử dụng Path Parameter, chính là biến `{status}` nằm trên URL.
# -> Nếu người dùng truyền giá trị nằm ngoài Enum, FastAPI sẽ tự động chặn lỗi 422 từ vòng gửi xe.


@app.get("/orders/status/{status}")
def get_orders_by_status(status: Status) -> Dict[str, Any]:

    # Dùng status.value để bóc chuỗi thô ra so sánh với chuỗi trong mảng orders
    filter_by_status = [o for o in orders if o.get("status") == status.value]

    # SỬA LỖI FORMAT: Trả về định dạng JSON Object đồng nhất cho hệ thống
    if not filter_by_status:
        return {
            "message": f"Không có sản phẩm nào có trạng thái là: {status.value}",
            "data": []
        }

    return {
        "message": f"Sản phẩm có trạng thái {status.value}",
        "data": filter_by_status
    }
