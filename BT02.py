""" 
    Phân tích lỗi:
    transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu
    transaction.split("-") là sai, do chương trình đang tách theo dấu gạch ngang thay vì dấu |
    Sau khi dùng split("|"), mỗi phần dữ liệu vẫn còn khoảng trắng dư nên cần dùng .strip() cho từng phần để làm sạch dữ liệu
    Biến amount ban đầu là chuỗi (str), vì vậy cần chuyển sang kiểu số (int)
 """

transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

transaction = transaction.strip()

parts = transaction.split("|")

student_name = parts[0].strip().title()

course_code = parts[1].strip()

amount = int(parts[2].strip())

status = parts[3].strip().upper()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", amount, "VND")
print("Trạng thái:", status)