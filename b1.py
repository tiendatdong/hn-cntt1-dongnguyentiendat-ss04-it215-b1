"""
Vì sao GET /products/1 trả về 404 Not Found?  
Vì trong code hiện tại, route được khai báo là @app.get("/products/product_id"). Đây là một đường dẫn tĩnh, nghĩa là FastAPI chỉ hiểu URL /products/product_id chứ không hiểu /products/1. Do đó khi gọi /products/1, hệ thống không khớp được route và trả về 404.

Dòng code khai báo sai Path Parameter:

python
@app.get("/products/product_id")
Đây là chỗ sai.

Vì sao /products/product_id không phải là Path Parameter?  
Vì Path Parameter trong FastAPI phải được khai báo bằng cú pháp {tên_biến} trong dấu ngoặc nhọn. Ví dụ: /products/{product_id}. Còn /products/product_id chỉ là một chuỗi cố định.
"""
from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    return {"message": f"Không tìm thấy sản phẩm với id = {product_id}"}
