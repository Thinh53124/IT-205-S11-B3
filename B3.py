product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]


# Hiển thị danh sách sản phẩm
def display_products():
    if not product_list:
        print("Danh sách sản phẩm hiện đang trống.")
        return

    print("Danh sách sản phẩm hiện tại:")
    for index, product in enumerate(product_list, start=1):
        print(
            f"{index}. Mã SP: {product['product_id']} | "
            f"Tên: {product['product_name']} | "
            f"Giá: {product['price']} | "
            f"Số lượng: {product['quantity']}"
        )


# Tìm sản phẩm theo mã
def find_product_by_id(product_id):
    for product in product_list:
        if product["product_id"] == product_id:
            return product
    return None


# Kiểm tra số nguyên dương
def is_positive_integer(value):
    try:
        value = int(value)
        return value > 0
    except ValueError:
        return False


# Thêm sản phẩm
def add_product():
    product_id = input("Nhập mã sản phẩm: ").strip().upper()

    if find_product_by_id(product_id):
        print("Mã sản phẩm bị trùng")
        return

    product_name = input("Nhập tên sản phẩm: ").strip()

    price = input("Nhập giá sản phẩm: ").strip()
    quantity = input("Nhập số lượng sản phẩm: ").strip()

    if not is_positive_integer(price):
        print("Giá không hợp lệ")
        return

    if not is_positive_integer(quantity):
        print("Số lượng không hợp lệ")
        return

    new_product = {
        "product_id": product_id,
        "product_name": product_name,
        "price": int(price),
        "quantity": int(quantity)
    }

    product_list.append(new_product)
    print("Thêm sản phẩm thành công")


# Cập nhật sản phẩm
def update_product():
    product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

    product = find_product_by_id(product_id)

    if not product:
        print("Không tìm thấy mã sản phẩm cần cập nhật!")
        return

    product_name = input("Nhập tên sản phẩm mới: ").strip()

    price = input("Nhập giá sản phẩm mới: ").strip()
    if not is_positive_integer(price):
        print("Giá không hợp lệ")
        return

    quantity = input("Nhập số lượng mới: ").strip()
    if not is_positive_integer(quantity):
        print("Số lượng không hợp lệ")
        return

    product["product_name"] = product_name
    product["price"] = int(price)
    product["quantity"] = int(quantity)

    print("Cập nhật sản phẩm thành công")


# Xóa sản phẩm
def delete_product():
    product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()

    product = find_product_by_id(product_id)

    if not product:
        print("Không tìm thấy mã sản phẩm cần xoá!")
        return

    product_list.remove(product)
    print("Xóa sản phẩm thành công")


# Chương trình chính
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if choice == "1":
        display_products()

    elif choice == "2":
        add_product()

    elif choice == "3":
        update_product()

    elif choice == "4":
        delete_product()

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        

"""
Phân tích Input/Output:

Input:
- choice: str (lựa chọn menu)
- product_id: str
- product_name: str
- price: str -> int sau khi kiểm tra
- quantity: str -> int sau khi kiểm tra

Output:
- Danh sách sản phẩm
- Thông báo thêm/cập nhật/xóa thành công
- Thông báo lỗi dữ liệu không hợp lệ
- Thông báo thoát chương trình

Đề xuất giải pháp:
- Sử dụng list chứa các dictionary để lưu danh sách sản phẩm
- Dùng strip() và upper() để chuẩn hóa mã sản phẩm
- Dùng hàm tìm kiếm sản phẩm theo product_id
- Dùng int() kết hợp try-except để kiểm tra số nguyên dương
- Dùng append() để thêm sản phẩm
- Dùng remove() để xóa sản phẩm
- Cập nhật trực tiếp giá trị trong dictionary bằng key

Thuật toán:

Bước 1:
- Khởi tạo danh sách sản phẩm

Bước 2:
- Hiển thị menu

Bước 3:
- Nhận lựa chọn người dùng

Bước 4:
- Nếu chọn 1:
    + Hiển thị toàn bộ sản phẩm

- Nếu chọn 2:
    + Nhập thông tin sản phẩm
    + Chuẩn hóa mã sản phẩm
    + Kiểm tra trùng mã
    + Kiểm tra giá và số lượng hợp lệ
    + Thêm sản phẩm vào danh sách

- Nếu chọn 3:
    + Nhập mã sản phẩm
    + Tìm sản phẩm
    + Nếu tồn tại thì cập nhật thông tin
    + Nếu không tồn tại thì báo lỗi

- Nếu chọn 4:
    + Nhập mã sản phẩm
    + Tìm sản phẩm
    + Nếu tồn tại thì xóa
    + Nếu không tồn tại thì báo lỗi

- Nếu chọn 5:
    + Thoát chương trình

- Ngược lại:
    + Thông báo lựa chọn không hợp lệ

Bước 5:
- Quay lại menu cho đến khi người dùng chọn 5
"""