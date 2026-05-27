cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n" + "="*60)
    print("                  SHOPEE CART MANAGEMENT SYSTEM")
    print("="*60)
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của một sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("-" * 60)
    
    choice = input("Mời bạn chọn chức năng (1-5): ").strip()

    if choice == "1":
        print("\n" + "="*60)
        print("                  CHI TIẾT GIỎ HÀNG")
        print("="*60)
        
        if not cart_items:
            print("Giỏ hàng trống!")
        else:
            print(f"{'STT':<3} {'Mã SP':<6} {'Tên Sản Phẩm':<30} {'SL':<4} {'Đơn Giá':<12} {'Thành Tiền':<15}")
            print("-" * 80)
            
            total_quantity = 0
            total_money = 0

            for i in range(len(cart_items)):
                item = cart_items[i]
                id = item[0]
                name = item[1]
                quantity = item[2]
                price = item[3]
                money = quantity * price
                total_quantity += quantity
                total_money += price
                
                print(f"{i+1:<3} {id:<6} {name:<30} {quantity:<4} {price:>12,}đ {money:>15,}đ")
            
            print("-" * 80)
            print(f"→ Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
            print(f"→ TỔNG TIỀN THANH TOÁN: {total_money:,}đ")

    elif choice == "2":
        print("\n" + "="*60)
        print("                  THÊM SẢN PHẨM MỚI")
        print("="*60)
        
        id = input("Nhập Mã sản phẩm: ").strip()
        if not id:
            print("Mã sản phẩm không được để trống!")
            continue
            
        name = input("Nhập Tên sản phẩm: ").strip()
        if not name:
            print("Tên sản phẩm không được để trống!")
            continue

        quantity_inp = input("Nhập Số lượng: ").strip()
        if not quantity_inp.isdigit():
            print("Số lượng phải là số nguyên dương!")
            continue
        quantity = int(quantity_inp)

        price_inp = input("Nhập Đơn giá (VND): ").strip()
        if not price_inp.isdigit():
            print("Đơn giá phải là số nguyên!")
            continue
        price = int(price_inp)

        if quantity <= 0:
            print("Số lượng phải lớn hơn 0!")
            continue
        if price < 0:
            print("Đơn giá không được âm!")
            continue

        found = False
        for i in range(len(cart_items)):
            if cart_items[i][0].upper() == id.upper():
                cart_items[i][2] += quantity
                print(f"Đã cập nhật số lượng cho sản phẩm '{id}'. Số lượng mới: {cart_items[i][2]}")
                found = True
                break
        
        if not found:
            cart_items.append([id.upper(), name, quantity, price])
            print(f"Đã thêm sản phẩm mới '{name}' vào giỏ hàng!")

    elif choice == "3":
        print("\n" + "="*60)
        print("                  CẬP NHẬT SỐ LƯỢNG")
        print("="*60)
        
        id = input("Nhập Mã sản phẩm cần cập nhật: ").strip()
        
        found = False
        for i in range(len(cart_items)):
            if cart_items[i][0].upper() == id.upper():
                quantity_inp = input("Nhập số lượng mới: ").strip()
                if not quantity_inp.isdigit():
                    print("Số lượng phải là số nguyên!")
                else:
                    quantity_new = int(quantity_inp)
                    if quantity_new <= 0:
                        print("Số lượng phải lớn hơn 0!")
                    else:
                        cart_items[i][2] = quantity_new
                        print(f"Đã cập nhật số lượng sản phẩm '{id}' thành {quantity_new}")
                found = True
                break
        
        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng!")

    elif choice == "4":
        print("\n" + "="*60)
        print("                  XÓA SẢN PHẨM")
        print("="*60)
        
        id = input("Nhập Mã sản phẩm cần xóa: ").strip()
        
        found = False
        for i in range(len(cart_items)):
            if cart_items[i][0].upper() == id.upper():
                name = cart_items[i][1]
                confirm = input(f"Bạn có chắc muốn xóa '{name}'? (y/n): ").strip().lower()
                if confirm == 'y':
                    del cart_items[i]
                    print(f"Đã xóa sản phẩm '{name}' khỏi giỏ hàng!")
                else:
                    print("Đã hủy thao tác xóa.")
                found = True
                break
        
        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng!")

    elif choice == "5":
        print("\nCảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")
