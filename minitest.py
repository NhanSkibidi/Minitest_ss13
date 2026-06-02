staff = []
next_id = 101

while True:
    print("""
    QUẢN LÝ NHÂN SỰ - STAFF MANAGER
===============================================
1. Thêm nhân viên mới
2. Danh sách nhân viên
3. Tìm kiếm nhân viên
4. Xóa nhân viên khỏi hệ thống
5. Thoát chương trình
""")
    choose = int(input("Chọn 1 - 5: "))
    match choose:
        case 1:
            while True:
                name = input("Nhập tên nhân viên: ").strip()
                if name:
                    break
                print("Tên không được để trống")

            while True:
                try:
                    salary = float(input("Nhập mức lương: "))
                    if salary > 0:
                        break
                    print("Lương phải là số dương (> 0)")
                except ValueError:
                    print("Lương phải là số")

            new_employee = {
                'id': next_id,
                'name': name,
                'salary': salary
            }
            staff.append(new_employee)
            print(f"Thêm thành công! ID: {next_id}")
            next_id += 1

        case 2:
            if not staff:
                print("Chưa có dữ liệu")
            else:
                print("ID | Tên Nhân Viên | Mức Lương")
                for s in staff:
                    print(f"{s['id']} | {s['name']} | {s['salary']} ")

        case 3:
            keyword = input("Nhập ID nhân viên: ").strip()
            found = False
            for p in staff:
                if str(p["id"]) == keyword:
                    print(f"ID: {p['id']} | Tên: {p['name']} | Lương: {p['salary']} ")
                    found = True
                    break
            if not found:
                print("Không tìm thấy!")

        case 4:
            code = input("Nhập ID cần xóa: ").strip()
            for i in staff:
                if str(i["id"]) == code:
                    confirm = input("Bạn có muốn xóa (y/n): ")
                    if confirm.lower() == "y":
                        staff.remove(i)
                        print(f"Đã xóa nhân viên ID {code}")
                    break
            else:
                print("Không tìm thấy!")

        case 5:
            print("Thoát!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
