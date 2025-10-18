from until import get_collection
from datetime import datetime

# ===== 1. XEM DANH SÁCH ĐƠN HÀNG =====
def get_all_orders():
    collection = get_collection()
    orders = collection.find()
    return list(orders)


# ===== 2. THÊM ĐƠN HÀNG =====
def add_order(order_id, customer_name, customer_email, products):
    collection = get_collection()
    total_amount = sum(p["price"] * p["quantity"] for p in products)
    new_order = {
        "order_id": order_id,
        "customer_name": customer_name,
        "customer_email": customer_email,
        "products": products,
        "total_amount": total_amount,
        "status": "Đang xử lý",
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    }
    result = collection.insert_one(new_order)
    print("✅ Đã thêm đơn hàng, ID:", result.inserted_id)


# ===== 3. CẬP NHẬT TRẠNG THÁI =====
def update_order_status(order_id, new_status):
    collection = get_collection()
    result = collection.update_one(
        {"order_id": order_id},
        {"$set": {"status": new_status, "updated_at": datetime.now()}}
    )
    if result.modified_count > 0:
        print("✅ Đã cập nhật trạng thái cho đơn hàng", order_id)
    else:
        print("⚠️ Không tìm thấy đơn hàng.")


# ===== 4. XÓA ĐƠN HÀNG =====
def delete_order(order_id):
    collection = get_collection()
    result = collection.delete_one({"order_id": order_id})
    if result.deleted_count > 0:
        print("🗑️ Đã xoá đơn hàng", order_id)
    else:
        print("⚠️ Không tìm thấy đơn hàng.")


# ===== 5. THỐNG KÊ ĐƠN HÀNG THEO TRẠNG THÁI =====
def order_statistics():
    collection = get_collection()
    pipeline = [
        {"$group": {
            "_id": "$status",
            "so_don": {"$sum": 1},
            "tong_tien": {"$sum": "$total_amount"}
        }},
        {"$sort": {"so_don": -1}}
    ]
    results = collection.aggregate(pipeline)

    print("\n📊 THỐNG KÊ ĐƠN HÀNG THEO TRẠNG THÁI:")
    for r in results:
        print(f"- {r['_id']}: {r['so_don']} đơn | Tổng tiền: {r['tong_tien']:,} VND")
