cart_items = [
         {
         	"id": "P001",
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon",
         	"number": 2,
         	"price": 150000
         }
]

while True:
    print("\n==================================================")
    print("          SHOPEE CART MANAGEMENT SYSTEM           ")
    print("==================================================")
    print("[1] Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("[2] Thêm sản phẩm mới / Cộng dồn số lượng")
    print("[3] Cập nhật số lượng của một sản phẩm")
    print("[4] Xóa sản phẩm khỏi giỏ hàng")
    print("[5] Thoát chương trình")
    print("--------------------------------------------------")

    user_choice = input("Mời bạn chọn chức năng (1-5): ").strip()
    print("--------------------------------------------------")

    if user_choice not in ['1', '2', '3', '4', '5']:
        print("Lỗi: Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")
        continue

    if user_choice == "1":
        print("--- CHI TIẾT ĐƠN HÀNG ---")
        print(f"{'STT':<4} | {'Mã SP':<6} | {'Tên Sản Phẩm':<25} | {'SL':<4} | {'Đơn Giá':<12} | {'Thành Tiền'}")
        print("-" * 75)

        total_quantity = 0
        total_amount = 0
        stt = 1

        for item in cart_items:
            item_id = item['id']
            item_name = item['name']
            item_number = item['number']
            item_price = item['price']

            sub_total = item_number * item_price

            total_quantity += item_number
            total_amount += sub_total

            print(
                f"{stt:<4} | {item_id:<6} | {item_name:<25} | {item_number:<4} | {item_price:<11,}đ | {sub_total:,}đ")

            stt += 1

        print("-" * 75)
        print(f"⇒ Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
        print(f"⇒ TỔNG TIỀN THANH TOÁN: {total_amount:,}đ")

    elif user_choice == "2":
        print("\n--- THÊM SẢN PHẨM MỚI / CỘNG DỒN SỐ LƯỢNG ---")
        input_id = input("Nhập mã sản phẩm: ").strip().upper()
        input_name = input("Nhập tên sản phẩm: ").strip()
        input_num_str = input("Nhập số lượng: ").strip()
        input_price_str = input("Nhập đơn giá: ").strip()

        if not input_num_str.isdigit() or not input_price_str.isdigit():
            print("Lỗi: Số lượng và đơn giá phải là số nguyên dương hợp lệ!")
            continue

        input_num = int(input_num_str)
        input_price = int(input_price_str)

        if input_num <= 0 or input_price < 0:
            print(" Lỗi: Số lượng nhập phải > 0 và Đơn giá phải >= 0!")
            continue

        is_exist = False
        for item in cart_items:
            if item["id"] == input_id:
                item["number"] += input_num
                is_exist = True
                print(f"Đã cộng dồn thành công {input_num} sản phẩm vào mã {input_id}.")
                break

        if not is_exist:
            new_item = {
                "id": input_id,
                "name": input_name,
                "number": input_num,
                "price": input_price
            }
            cart_items.append(new_item)
            print(f"Đã thêm mới thành công sản phẩm {input_name} vào giỏ hàng.")
    elif user_choice == "3":
        print("\n--- CẬP NHẬT SỐ LƯỢNG SẢN PHẨM ---")
        input_id = input("Nhập mã sản phẩm cần sửa: ").strip().upper()
        new_num_str = input("Nhập số lượng mới: ").strip()

        if not new_num_str.isdigit():
            print("Lỗi: Số lượng mới phải là số nguyên dương hợp lệ!")
            continue

        new_num = int(new_num_str)
        if new_num <= 0:
            print("Lỗi: Số lượng cập nhật phải lớn hơn 0!")
            continue

        is_found = False
        for item in cart_items:
            if item["id"] == input_id:
                item["number"] = new_num
                is_found = True
                print(f"Đã cập nhật số lượng mới cho mã sản phẩm {input_id} thành {new_num}.")
                break

        if not is_found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif user_choice == '4':
        print("\n--- XÓA SẢN PHẨM KHỎI GIỎ HÀNG ---")
        input_id = input("Nhập mã sản phẩm muốn xóa: ").strip().upper()

        delete_index = -1
        for i in range(len(cart_items)):
            if cart_items[i]["id"] == input_id:
                delete_index = i
                break

        if delete_index != -1:
            removed_product = cart_items.pop(delete_index)
            print(f"Đã xóa hoàn toàn sản phẩm '{removed_product['name']}' ({input_id}) khỏi giỏ hàng.")
        else:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")
    elif user_choice == "5":
        print("Thoát thôi")
        break


