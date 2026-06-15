from datetime import datetime

def evaluate_flex_time(attendance_list):
    print("--- KẾT QUẢ ĐÁNH GIÁ FLEX-TIME ---")
    time_format = "%H:%M"
    late_limit = datetime.strptime("10:00", time_format)

    for emp in attendance_list:
        check_in_str, check_out_str = emp["times"]
        if check_out_str is None:
            print(f"{emp['id']} - {emp['name']}: Đang làm việc (Chưa đủ dữ liệu tính toán).")
            continue
        time_in = datetime.strptime(check_in_str, time_format)
        time_out = datetime.strptime(check_out_str, time_format)
        if time_in > late_limit:
            print(f"⚠️ {emp['id']} - Vi phạm: Đến muộn quá 90 phút ({check_in_str}).")
        else:
            duration = time_out - time_in
            duration_hours = duration.total_seconds() / 3600
            
            if duration_hours < 9:
                print(f"{emp['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ (Làm được {duration_hours:.1f}h).")
            else:
                print(f"{emp['id']} - Hợp lệ: Hoàn thành ca làm việc ({duration_hours:.1f}h).")