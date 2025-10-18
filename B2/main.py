from orders_crud import get_all_orders, add_order, update_order_status, delete_order, order_statistics

if __name__ == "__main__":
    while True:
        print("\n===== MENU QUẢN LÝ ĐƠN HÀNG =====")
        print("1. Xem danh sách đơn hàng")
        print("2. Thêm đơn hàng mới")
        print("3. Cập nhật trạng thái đơn hàng")
        print("4. Xóa đơn hàng")
        print("5. Thống kê đơn hàng theo trạng thái")
        print("q. Thoát")

        choice = input("👉 Chọn chức năng: ")

        if choice == "1":
            orders = get_all_orders()
            print("\n📦 DANH SÁCH ĐƠN HÀNG:")
            for o in orders:
                print(f"{o['order_id']} | {o['customer_name']} | {o['status']} | Tổng tiền: {o['total_amount']:,} VND")

        elif choice == "2":
            order_id = input("Mã đơn hàng: ")
            name = input("Tên khách hàng: ")
            email = input("Email: ")
            num = int(input("Số sản phẩm: "))

            products = []
            for i in range(num):
                print(f"Sản phẩm #{i+1}")
                pid = input(" - Mã sản phẩm: ")
                pname = input(" - Tên sản phẩm: ")
                price = float(input(" - Giá: "))
                quantity = int(input(" - Số lượng: "))
                products.append({
                    "product_id": pid,
                    "name": pname,
                    "price": price,
                    "quantity": quantity
                })

            add_order(order_id, name, email, products)

        elif choice == "3":
            order_id = input("Nhập mã đơn hàng cần cập nhật: ")
            status = input("Trạng thái mới (Đang xử lý / Hoàn thành / Đã hủy): ")
            update_order_status(order_id, status)

        elif choice == "4":
            order_id = input("Nhập mã đơn hàng cần xoá: ")
            delete_order(order_id)

        elif choice == "5":
            order_statistics()

        elif choice.lower() == "q":
            print("👋 Thoát chương trình.")
            break

        else:
            print("⚠️ Lựa chọn không hợp lệ, vui lòng thử lại!")
