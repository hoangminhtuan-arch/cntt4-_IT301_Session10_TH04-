
"""
Chương trình menu dòng lệnh đọc báo VnExpress.
Chạy: python main.py
"""

from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """In menu chính."""

    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def main():
    """Chạy chương trình menu."""

    reader = Reader()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            # Chức năng 1: Xem bài đang đọc
            if choice == "1":
                print(f"Đang đọc: {reader.current}")

            # Chức năng 2: Mở bài
            elif choice == "2":
                text = input("Mã bài: ")
                code = visit(reader, text)
                print(f"Đang đọc: {code}")

            # Chức năng 3: Quay lại
            elif choice == "3":
                code = go_back(reader)
                print(f"Đang đọc: {code}")

            # Chức năng 4: Tiến tới
            elif choice == "4":
                code = go_forward(reader)
                print(f"Đang đọc: {code}")

            # Chức năng 5: Xem lịch sử
            elif choice == "5":
                print("\n1. Lịch sử quay lại")
                print("2. Lịch sử tiến tới")

                sub_choice = input("Chọn lịch sử (1-2): ").strip()

                if sub_choice == "1":
                    books = history(reader, "back")

                elif sub_choice == "2":
                    books = history(reader, "forward")

                else:
                    print("Lựa chọn không hợp lệ.")
                    continue

                if books:
                    print(", ".join(books))
                else:
                    print("(trống)")

            # Chức năng 6: Thoát
            elif choice == "6":
                print("Cảm ơn bạn đã đọc VnExpress!")
                break



            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
