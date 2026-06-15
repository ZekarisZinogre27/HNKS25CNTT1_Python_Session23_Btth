def show_attendance_table(attendance_list):
    print("--- BẢNG CHẤM CÔNG ---")
    print(f"{'Mã NV':<6} | {'Tên Nhân Viên':<18} | {'Giờ Vào':<7} | {'Giờ Ra'}")
    print("-" * 50)
    for emp in attendance_list:
        giocong_vao = emp["times"][0]
        giocong_ra = emp["times"][1] if emp["times"][1] else "[Đang làm việc]"
        print(f"{emp['id']:<6} | {emp['name']:<18} | {giocong_vao:<7} | {giocong_ra}")
    print("-" * 50)