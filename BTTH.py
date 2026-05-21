number_of_employees = int(input("Nhập số lượng nhân viên: "))

for employee in range(number_of_employees):
    name = input("\nNhập tên nhân viên: ")
    working_day = int(input("Nhập số ngày làm: "))

    if working_day < 0 or working_day > 22:
        print("Dữ liệu không hợp lệ")
        continue

    if working_day == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue

    print(f"{name}: ", end="")
    for day in range(working_day):
        print("*", end="")
    print()  

    if working_day >= 18:
        msg = "Làm việc chăm chỉ"
    elif working_day < 10:
        msg = "Làm việc ít"
    else:
        msg = "Làm việc bình thường"

    print(msg)