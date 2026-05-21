branch_quantity = int(input("Nhập số lượng chi nhánh: "))
for i in range(branch_quantity):
    print(f"Chi nhánh {i + 1}:")
    for j in range(2):
        students = int(input(f"Nhập số học viên đi học của lớp {j + 1}: "))
        while students < 0:
            print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            students = int(input(f"Nhập số học viên đi học của lớp {j + 1}: "))

        if students == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
            continue

        if students >= 20:
            print(f"Chi nhánh {i + 1} - Lớp {j + 1}: Lớp học ổn định")
        else:
            print(f"Chi nhánh {i + 1} - Lớp {j + 1}: Lớp cần được theo dõi")