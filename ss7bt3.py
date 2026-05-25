raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu")
    print("3. Tìm theo ID")
    print("4. Thoát")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        print(raw_data)

    elif choice == "2":
        print("\n{:<10} {:<20} {:<18} {:<10}".format(
            "ID", "HỌ TÊN", "SĐT", "PHÒNG"
        ))

        for emp in raw_data.split("|"):
            parts = emp.split(";")

            emp_id = parts[0].strip().upper()
            name = parts[1].strip().title()

            phone = parts[2].replace("-", "").strip()

            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"

            department = parts[3].strip().upper()

            print("{:<10} {:<20} {:<18} {:<10}".format(
                emp_id,
                name,
                phone,
                department
            ))

    elif choice == "3":
        search_id = input("Nhập ID: ").strip().upper()

        found = False

        for emp in raw_data.split("|"):
            parts = emp.split(";")

            emp_id = parts[0].strip().upper()
            name = parts[1].strip().title()

            phone = parts[2].replace("-", "").strip()

            if phone.isdigit():
                phone = "******" + phone[-4:]
            else:
                phone = "Invalid Format"

            department = parts[3].strip().upper()

            if emp_id == search_id:
                print("\nID:", emp_id)
                print("Họ tên:", name)
                print("SĐT:", phone)
                print("Phòng:", department)

                found = True
                break

        if not found:
            print("Không tìm thấy nhân viên")

    elif choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ!")

# 
# 1. Input / Output
# Input:
# raw_data (string)
# Nhiều nhân viên, phân tách bởi |, mỗi bản ghi:
# ID ; Name ; Phone ; Department
# Output:
# Hiển thị dữ liệu gốc
# Hiển thị dữ liệu chuẩn hóa (bảng)
# Tìm kiếm theo ID
# 2. Xử lý chính
# Tách record theo |
# Tách field theo ;
# Chuẩn hóa:
# ID → upper + strip
# Name → title + strip
# Phone → bỏ -, nếu số thì mask ******xxxx, sai → Invalid
# Department → upper + strip
# Bỏ record thiếu dữ liệu
# 3. Edge cases
# Thiếu field
# SĐT có chữ
# Thừa khoảng trắng
# Record rỗng