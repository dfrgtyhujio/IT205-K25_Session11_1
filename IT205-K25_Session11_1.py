# Tuple 'product_info' có 4 phần tử.
# "SP001" ở index 0 -> Dòng 'product_info[1]' lấy sai vì index 1 là tên sản phẩm.
# "Áo polo nam" ở index 1 -> Dòng 'product_info[2]' lấy sai vì index 2 là kích cỡ.
# Không có phương thức '.length()' -> Phải dùng hàm 'len()' để đếm phần tử.
# Không được phép gán trực tiếp 'product_info[3] = 279000' vì tuple là bất biến (immutable).
# Cách xử lý: Tạo một tuple mới chứa các thông tin cũ và giá trị giá bán mới.


# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# Cập nhật giá bán
product_info_updated = (product_info[0], product_info[1], product_info[2], 279000)


print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info_updated)
