#  code sau khi sửa: 

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip()
student_name = student_name.title()

student_code = student_code.strip()
student_code = student_code.upper()

email = email.strip()
email = email.lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)


# PHÂN TÍCH LỖI
# Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
# vì student_name.strip() xóa khoảng trắng ở hai đầu chuỗi và tạo ra chuỗi mới, không gán lại giá trị cho biến student_name

# Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A" trong chương trình hiện tại?
# Vì student_name.title() không gán lại giá trị cho biến student_name nên giá trị chuỗi không thay đổi

# Vì sao student_code.upper() không làm mã học viên chuyển thành chữ hoa?
# Vì student_code.upper() không gán lại giá trị cho biến student_code nên giá trị chuỗi không thay đổii

# Vì sao email.lower() không làm email chuyển thành chữ thường?
# Vì email.lower() không gán lại giá trị cho biến email nên giá trị chuỗi không thay đổi

# Muốn các phương thức xử lý chuỗi có hiệu lực, cần làm gì?
# Cần gán lại giá trị cho biến student_name, student_code, email sau khi sử dụng các phương thức xử lý chuỗi