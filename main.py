"""Chương trình menu dòng lệnh quản lý hạn dùng Pharmacity."""

from han_dung import (
    make_lots, add_lot, sort_by_expiry,
    next_to_sell, expired
)


def show_menu():
    print()
    print("===== PHARMACITY - LÔ THUỐC THEO HẠN DÙNG =====")
    print("1. Xem lô theo hạn dùng")
    print("2. Nhập lô mới")
    print("3. Xuất lô hết hạn trước")
    print("4. Lô đã hết hạn tính đến ngày")
    print("5. Thoát")


def show_lots(lots):
    for code, drug, date in lots:
        print("%s | %s | %s" % (code, drug, date))


def main():
    lots = make_lots()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                show_lots(sort_by_expiry(lots))

            elif choice == "2":
                code = input("Mã lô: ")
                drug = input("Tên thuốc: ")
                date = input("Hạn dùng (YYYY-MM-DD): ")

                result = add_lot(lots, code, drug, date)
                print(f"Đã nhập lô {result}")

            elif choice == "3":
                lot = next_to_sell(lots)
                print(f"Đã xuất lô {lot[0]}")

            elif choice == "4":
                today = input("Ngày kiểm tra (YYYY-MM-DD): ")
                result = expired(lots, today)

                if not result:
                    print("Không có lô hết hạn")
                else:
                    show_lots(result)

            elif choice == "5":
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()