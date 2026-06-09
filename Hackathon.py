suppliers = []

def calculate_error_rate(total_quantity, defective_quantity):
    return (defective_quantity / total_quantity) * 100

def classify_supplier(error_rate):
    if error_rate < 1:
        return "Xuất sắc"
    elif error_rate < 5:
        return "Đạt chuẩn"
    elif error_rate < 10:
        return "Cảnh báo"
    else:
        return "Rủi ro"

def find_supplier_by_id(supplier_id):
    for supplier in suppliers:
        if supplier["id"] == supplier_id:
            return supplier
    return None

def show_suppliers():
    if not suppliers:
        print("Danh sách nhà cung cấp đang rỗng")
        return
    print(
        f"{'Mã NCC':<10}"
        f"{'Tên công ty':<25}"
        f"{'Mặt hàng':<20}"
        f"{'Tổng giao':<12}"
        f"{'Hàng lỗi':<12}"
        f"{'Tỷ lệ lỗi':<12}"
        f"{'Hàng uy tín':<15}"
    )
    for supplier in suppliers:
        print(
            f"{supplier['id']:<10}"
            f"{supplier['company_name']:<25}"
            f"{supplier['product_name']:<20}"
            f"{supplier['total_quantity']:<12}"
            f"{supplier['defective_quantity']:<12}"
            f"{supplier['error_rate']:<12.2f}"
            f"{supplier['rank']:<15}"
        )
def add_supplier():
    supplier_id = input("Nhập mã nhà cung cấp: ").strip()
    if supplier_id == "":
        print("Mã NCC không được để trống")
        return
    if find_supplier_by_id(supplier_id):
        print("Mã NCC đã tồn tại")
        return
    company_name = input("Nhập tên công ty: ").strip()
    if company_name == "":
        print("Tên công ty không được để trống")
        return
    product_name = input("Nhập mặt hàng chính: ").strip()
    if product_name == "":
        print("Tên mặt hàng không được để trống")
        return
    try:
        total_quantity = int(input("Nhập tổng số lượng giao: "))
        defective_quantity = int(input("Nhập số lượng lỗi: "))
        if total_quantity <= 0:
            print("Tổng số lượng phải > 0")
            return
        if defective_quantity < 0:
            print("Số lượng lỗi phải >= 0")
            return
        if defective_quantity > total_quantity:
            print("Số lượng lỗi không được lớn hơn tổng giao")
            return
    except ValueError:
        print("Dữ liệu nhập không hợp lệ")
        return
    error_rate = calculate_error_rate(
        total_quantity,
        defective_quantity
    )
    rank = classify_supplier(error_rate)
    supplier={
        "id": supplier_id,
        "company_name": company_name,
        "product_name": product_name,
        "total_quantity": total_quantity,
        "defective_quantity": defective_quantity,
        "error_rate": error_rate,
        "rank": rank
    }
    suppliers.append(supplier)
    print("Thêm nhà cung cấp thành công")
def update_supplier():
    supplier_id = input("Nhập mã NCC cần cập nhật: ").strip()
    supplier = find_supplier_by_id(supplier_id)
    if not supplier:
        print("Không tìm thấy nhà cung cấp")
        return
    product_name = input("Nhập mặt hàng mới: ").strip()
    try:
        total_quantity = int(input("Nhập tổng số lượng giao mới: "))
        defective_quantity = int(input("Nhập số lượng lỗi mới: "))
        if total_quantity <= 0:
            print("Tổng giao phải > 0")
            return
        if defective_quantity < 0:
            print("Số lượng lỗi phải >= 0")
            return
        if defective_quantity > total_quantity:
            print("Số lượng lỗi không được lớn hơn tổng giao")
            return
    except ValueError:
        print("Dữ liệu không hợp lệ")
        return
    error_rate = calculate_error_rate(
        total_quantity,
        defective_quantity
    )
    rank = classify_supplier(error_rate)
    supplier["product_name"] = product_name
    supplier["total_quantity"] = total_quantity
    supplier["defective_quantity"] = defective_quantity
    supplier["error_rate"] = error_rate
    supplier["rank"] = rank
    print("Cập nhật thành công")
def delete_supplier():
    supplier_id = input("Nhập mã NCC cần xóa: ").strip()
    supplier = find_supplier_by_id(supplier_id)
    if not supplier:
        print("Không tìm thấy nhà cung cấp")
        return
    confirm = input("Bạn có chắc muốn xóa nhà cung cấp này?(Y/N): ").upper()
    if confirm == "Y":
        suppliers.remove(supplier)
        print("Đã xóa thành công")
    else:
        print("Đã hủy thao tác")
def statistics():
    xuat_sac =0
    dat_chuan =0
    canh_bao =0
    rui_ro =0
    for supplier in suppliers:
        if supplier["rank"] == "Xuất sắc":
            xuat_sac+=1
        elif supplier["rank"] == "Đạt chuẩn":
            dat_chuan+=1
        elif supplier["rank"] == "Cảnh báo":
            canh_bao+=1
        else:
            rui_ro+=1
    print("\nTHOONGS KÊ")
    print("Xuất sắc:", xuat_sac)
    print("Đạt chuẩn:", dat_chuan)
    print("Cảnh báo:", canh_bao)
    print("Rủi ro:", rui_ro)
while True:
    print("\n=======QUẢN LÝ NHÀ CUNG CẤP=======")
    print("1. Hiển thị danh sách đối tác")
    print("2. Thêm nhà cung cấp mới")
    print("3. Cập nhật dữ liệu kiểm hàng")
    print("4. Xóa nhà cung cấp")
    print("5. Tìm kiếm nhà cung cấp")
    print("6. Thống kê chất lượng nguồn cung")
    print("7. Đánh giá uy tín tự dộng")
    print("8. Thoát chương trình")
    choice = input("Nhập lựa chọn: ")
    match choice:
        case "1":
            show_suppliers()
        case "2":
            add_supplier()
        case "3":
            update_supplier()
        case "4":
            delete_supplier()
        case "6":
            statistics()
        case "8":
            print("Cảm ơn đã sử dụng chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")