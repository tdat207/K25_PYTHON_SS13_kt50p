List = []
next_id = 101

while True:
    choice = input(""""
        ============ QUẢN LÝ NHÂN SỰ - STAFF MANAGER ============
        1. Thêm nhân viên mới
        2. Danh sách nhân viên
        3. Tìm kiêm nhân viên (theo mã)
        4. Xóa nhân viên khỏi hệ thông
        5. Thoát chương trình
                   
        Mời bạn nhập lựa chọn(1-5): """)

    match choice:
        case "1":
            name = input("Nhập tên nhân viên: ")

            while name == "":
                print("Tên nhân viên không được để trống!")
                name = input("Nhập lại tên nhân viên: ")

            salary = float(input("Nhập mức lương: "))

            while salary <= 0:
                print("Lương phải lớn hơn 0!")
                salary = float(input("Nhập lại mức lương: "))

            employee = {
                "id": next_id,
                "name": name,
                "salary": salary
            }

            List.append(employee)

            print(f"Thêm nhân viên thành công! ID: {next_id}")

            next_id += 1

        case "2":
            if len(List) == 0:
                print("Chưa có dữ liệu nhân sự!")
            else:
                print(f"{'ID':<10} | {'TÊN NHÂN VIÊN':<25} | {'MỨC LƯƠNG':<15}")
                print("-" * 60)

                for i, item in enumerate(List, start=101):
                    print(f"{i:<10} | {item['name']:<25} | {item['salary']:<15}")


        case "3":
            search_id = int(input("Nhập ID cần tìm: "))

            found = False

            for item in List:
                if item["id"] == search_id:
                    print(item)
                    found = True
                    break

            if found == False:
                print(f"Không tìm thấy nhân viên có ID {search_id}!")

        case "5":
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")