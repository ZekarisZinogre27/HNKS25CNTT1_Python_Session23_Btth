attendance_list = [
    {"id": "NV01", "name": "Nguyễn Văn A", "times": ("08:30", "17:30")},
    {"id": "NV02", "name": "Trần Thị B", "times": ("09:30", None)},
    {"id": "NV03", "name": "Lê Văn C", "times": ("10:15", "19:15")},
]

def clock_in(emp_id, name, check_in_time):
    for emp in attendance_list:
        if emp["id"] == emp_id:
            print(f"Thất bại: Mã nhân viên {emp_id} đã tồn tại!")
            return False
    new_emp = {
        "id": emp_id,
        "name": name,
        "times": (check_in_time, None)
    }
    attendance_list.append(new_emp)
    print(f"Thành công: Đã ghi nhận {emp_id} chấm công vào lúc {check_in_time}!")
    return True

def clock_out(emp_id, check_out_time):
    for emp in attendance_list:
        if emp["id"] == emp_id:
            old_check_in = emp["times"][0]
            emp["times"] = (old_check_in, check_out_time)
            print(f"Thành công: Đã ghi nhận {emp_id} chấm công ra lúc {check_out_time}!")
            return True
            
    print(f"Thất bại: Không tìm thấy mã nhân viên {emp_id}!")
    return False