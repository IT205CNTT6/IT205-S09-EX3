# 1. Phân tích Input/Output

# Input
# Lựa chọn menu	(String)
# Mã đơn hàng mới	(String)
# Mã đơn hàng cần xóa	(String)

# Output
# Hiển thị menu chức năng.
# Hiển thị danh sách đơn hàng.
# Thông báo thêm đơn hàng thành công.
# Thông báo xóa đơn hàng thành công hoặc không tìm thấy mã đơn hàng.
# Thông báo lỗi khi nhập menu không hợp lệ.
# Thông báo thoát chương trình.

# 2. Đề xuất giải pháp
# Khởi tạo dữ liệu
# order_list = ["GE001", "GE002", "GE003"]

# Chức năng 1: Hiển thị danh sách
# Kiểm tra độ dài danh sách.
# Nếu rỗng → thông báo danh sách trống.
# Nếu có dữ liệu → dùng enumerate() để in STT.

# Chức năng 2: Thêm đơn hàng
# Nhập mã đơn hàng.
# Chuẩn hóa dữ liệu:
# order_code = order_code.strip().upper()
# Thêm vào cuối danh sách bằng:
# order_list.append(order_code)


# Chức năng 3: Xóa đơn hàng
# Nhập mã cần xóa.
# Chuẩn hóa:
# order_code = order_code.strip().upper()
# Kiểm tra:
# if order_code in order_list:
# Nếu có:
# order_list.remove(order_code)
# Nếu không có:
# Hiển thị thông báo lỗi.
# Chức năng 4: Thoát
# In thông báo.
# Dùng:
# break
# để kết thúc vòng lặp.

# Kiểm tra:
# if choice not in ["1", "2", "3", "4"]:
# Hiển thị:
# Lựa chọn không hợp lệ, vui lòng nhập lại!



# 3. Thiết kế thuật toán (Pseudocode)
# Khởi tạo danh sách đơn hàng
# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn
#     Nếu lựa chọn = 1
#         Nếu danh sách rỗng
#             In danh sách trống
#         Ngược lại
#             Hiển thị toàn bộ đơn hàng


#     Nếu lựa chọn = 2
#         Nhập mã đơn hàng
#         Chuẩn hóa dữ liệu
#         Thêm vào danh sách
#         Thông báo thành công


#     Nếu lựa chọn = 3
#         Nhập mã cần xóa
#         Chuẩn hóa dữ liệu
#         Nếu tồn tại trong danh sách
#             Xóa đơn hàng
#             Thông báo thành công
#         Ngược lại
#             Thông báo không tìm thấy


#     Nếu lựa chọn = 4
#         In thông báo thoát
#         Dừng chương trình
#     Nếu nhập khác 1-4
#         Thông báo lựa chọn không hợp lệ

# Python code

order_list = ["GE001", "GE002", "GE003"]
while True:
    print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====\n" 

        "1. Hiển thị danh sách đơn hàng \n"
        "2. Thêm đơn hàng mới \n"
        "3. Xóa đơn hàng theo mã \n"
        "4. Thoát chương trình \n  ")
    
    choice = int(input("Nhập vào lựa chọn: "))

    match choice:
        case 1:
            for index, value in enumerate (order_list, start = 1):
                if len(order_list) == 0:
                    print("Danh sách đơn hàng hiện đang trống!")
                else:
                    print(f"Danh sách đơn hàng hiện tại: \n {index}. {value}")

        case 2:
            add_product = input("Thêm đơn hàng mới: ").strip().upper()
            order_list.append(add_product)
            print("Đã thêm đơn hàng mới!")

        case 3:
            remove_product = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
            if remove_product in order_list:
                order_list.remove(remove_product)
                print("Đã xóa xong!")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa")

        case 4:
            print("Thoát chương trình!")
            break

        case _:
            print("Yêu cầu không hợp lệ!")

