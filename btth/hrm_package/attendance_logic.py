def clock_in(attendance_book):
    employee_id = input("nhập mã nhân viên: ")
    for employee in attendance_book:
        if employee["id"] == employee_id:
            print("mã nhân viên đã tồn tại")
            return
    employee_name = input("nhập tên nhân viên: ")
    check_in_time = input("nhập giờ vào: ")
    attendance_book.append(
        {
            "id": employee_id,
            "name": employee_name,
            "times": (check_in_time, None)
        }
    )
    print( f"thành công: đã ghi nhận {employee_id} chấm công vào lúc {check_in_time}")
def clock_out(attendance_book):
    employee_id = input("nhập mã nhân viên: ")
    check_out_time = input("nhập giờ ra (HH:MM): ")
    for employee in attendance_book:
        if employee["id"] == employee_id:
            old_clock_in = employee["times"][0]
            employee["times"] = (
                old_clock_in,
                check_out_time
            )
            print(f"thành công đã ghi nhận giờ ra cho {employee_id}")
            return
    print("không tìm thấy nhân viên")