
"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên."""
    try:
        return int(input(prompt))
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def main():
    """Vòng lặp menu chính."""
    route = make_route()

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-5): ")

            if choice == "1":
                if len(route) == 0:
                    print("Lộ trình chưa có điểm dừng")
                else:
                    result = []
                    for i in range(len(route)):
                        result.append(f"{i + 1}. {route[i]}")
                    print(" -> ".join(result))

            elif choice == "2":
                pos = read_pos("Vị trí chèn: ")
                name = input("Tên điểm dừng: ")

                count = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {count} điểm).")

            elif choice == "3":
                pos = read_pos("Vị trí xóa: ")

                name, count = remove_stop(route, pos)
                print(f"Đã xóa {name} (dịch {count} điểm).")

            elif choice == "4":
                print()
                print("===== SẮP LẠI LỘ TRÌNH =====")
                print("1. Đảo ngược lộ trình")
                print("2. Bắt đầu từ điểm thứ k")

                sub_choice = input("Chọn chức năng (1-2): ")

                if sub_choice == "1":
                    count = reverse_route(route)
                    print(f"Đã đảo ngược lộ trình (đổi chỗ {count} lần).")

                elif sub_choice == "2":
                    pos = read_pos("Bắt đầu từ điểm thứ k: ")

                    count = rotate_route(route, pos)
                    print(f"Đã xoay lộ trình (đổi chỗ {count} lần).")

                else:
                    print("Lỗi: Lựa chọn không hợp lệ")

            elif choice == "5":
                print("Đã thoát chương trình.")
                break

            else:
                print("Lỗi: Lựa chọn không hợp lệ")

        except ValueError as e:
            print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()
