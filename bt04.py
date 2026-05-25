print("--- HỆ THỐNG CHUẨN HÓA DỮ LIỆU ĐĂNG KÝ ---")

# Nhập số lượng phiếu đăng ký
registration_count_str = input("Nhập số lượng phiếu đăng ký cần xử lý: ").strip()

# Kiểm tra dữ liệu nhập vào có phải số hay không để tránh lỗi
if not registration_count_str.isdigit() and not (registration_count_str.startswith("-") and registration_count_str[1:].isdigit()):
    print("Dữ liệu nhập không phải là số.")
else:
    registration_count = int(registration_count_str)

    # Số lượng phiếu đăng ký không hợp lệ
    if registration_count <= 0:
        print("Số lượng phiếu đăng ký không hợp lệ")
    else:
        # Vòng lặp xử lý từng phiếu đăng ký
        for i in range(1, registration_count + 1):
            print(f"\n--- Nhập dữ liệu cho phiếu thứ {i} ---")
            raw_data = input("Dữ liệu (Họ tên | Khóa học | Mã HV | Email): ")
            
            # Tách chuỗi dữ liệu thành các phần dựa trên dấu phân cách "|"
            parts = raw_data.split("|")
            
            # Chuỗi nhập không đủ 4 phần dữ liệu
            if len(parts) != 4:
                print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
                continue
                
            # Trích xuất và chuẩn hóa từng phần dữ liệu
            student_name = parts[0].strip().title()
            course_name = parts[1].strip().title()
            student_id = parts[2].strip().upper()
            email = parts[3].strip().lower()
            
            # Email không chứa ký tự @
            if "@" not in email:
                print("Email không hợp lệ. Bỏ qua phiếu này")
                continue
                
            # Mã học viên quá ngắn (nhỏ hơn 5 ký tự)
            if len(student_id) < 5:
                print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
                continue
                
            # Tạo mã xác nhận (Ví dụ: RK-001_PYTHON-BASIC)
            # Thay thế khoảng trắng trong tên khóa học thành dấu gạch ngang và viết hoa
            formatted_course = course_name.upper().replace(" ", "-")
            confirmation_code = f"{student_id}_{formatted_course}"
            
            # In ra kết quả đã được chuẩn hóa
            print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
            print(f"Học viên: {student_name}")
            print(f"Khóa học: {course_name}")
            print(f"Mã học viên: {student_id}")
            print(f"Email: {email}")
            print(f"Mã xác nhận: {confirmation_code}")