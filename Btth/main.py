from hrm_package.attendance_logic import attendance_list, clock_in, clock_out
from hrm_package.time_calc import evaluate_flex_time
from hrm_package.ui_display import show_attendance_table

def main():
    while True:
        print("===== HỆ THỐNG QUẢN LÝ HRMS =====")
        print("1. Xem bảng chấm công")
        print("2. Chấm công Vào (Clock-in)")
        print("3. Chấm công Ra (Clock-out)")
        print("4. Đánh giá vi phạm Flex-time")
        print("5. Thoát chương trình")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            show_attendance_table(attendance_list)
            
        elif choice == "2":
            print("*** Chức năng 2: Chấm công Vào (Clock-in)")
            emp_id = input("Nhập mã nhân viên: ").strip()
            name = input("Nhập tên nhân viên: ").strip()
            check_in_time = input("Nhập giờ vào (HH:MM): ").strip()
            clock_in(emp_id, name, check_in_time)
            
        elif choice == "3":
            print("*** Chức năng 3: Chấm công Ra (Clock-out)")
            emp_id = input("Nhập mã nhân viên: ").strip()
            check_out_time = input("Nhập giờ ra (HH:MM): ").strip()
            clock_out(emp_id, check_out_time)
            
        elif choice == "4":
            print("*** Chức năng 4: Đánh giá vi phạm")
            evaluate_flex_time(attendance_list)
            
        elif choice == "5":
            print("Thoát chương trình. Tạm biệt!")
            break
            
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5.")
main()