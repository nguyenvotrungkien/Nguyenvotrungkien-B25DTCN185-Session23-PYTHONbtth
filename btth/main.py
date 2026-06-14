from hrm_package.ui_display import display_records
from hrm_package.attendance_logic import (clock_in,clock_out)
from hrm_package.time_calc import (evaluate_flex_time as evaluate_shifts)
attendance_book = [
    {
        "id": "NV01",
        "name": "Nguyễn Văn A",
        "times": ("08:30", "17:30")
    },
    {
        "id": "NV02",
        "name": "Trần Thị B",
        "times": ("09:30", None)
    },
    {
        "id": "NV03",
        "name": "Lê Văn C",
        "times": ("10:15", "19:15")
    }
]
if __name__ == "__main__":
    while True:
        print("=== HỆ THỐNG CHẤM CÔNG RIKKEI ===")
        print("1. xem bảng chấm công")
        print("2. chấm công vào")
        print("3. chấm công ra")
        print("4. đánh giá vi phạm")
        print("5. thoát")
        choice = input("chọn chức năng: ")
        if choice == "1":
            display_records(attendance_book)
        elif choice == "2":
            clock_in(attendance_book)
        elif choice == "3":
            clock_out(attendance_book)
        elif choice == "4":
            evaluate_shifts(attendance_book)
        elif choice == "5":
            print("đã thoát chương trình")
            break
        else:
            print("lựa chọn không hợp lệ")