for employees in range(1,4):
    employee_id = input(f"Nhập id của nhân viên  {employees}")
    employee_name = input(f"Nhập tên của nhân viên  {employees}")
    employee_department = input(f"Nhập ban công tác của nhân viên  {employees}")

    #sau khi nhập , câu lệnh if else này sẽ kiểm tra xem tất cả các trường đã ghi đủ chưa , nếu không -> in ra cảnh báo
    if employee_id.strip() != "" and employee_name.strip() != "" and employee_department.strip() != "":
        print(f"""  \n
                    ------------------------------
                    Mã nhân viên : {employee_id}
                    Họ và tên nhân viên : {employee_name}
                    Phòng ban công tác : {employee_department}
                    -------------------------------
        """)
    else:
        print("CẢNH BÁO : Dữ liệu tên hoặc mã không hợp lệ , hủy bỏ tạo hồ sơ nhân viên này")
 
