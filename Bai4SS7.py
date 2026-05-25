# Phân tích 
# Đầu tiên chúng ta cần tạo 1 biến để lấy số lượng phiếu từ người dùng 
# Sau đó chạy vòng for theo số lần theo số lần với số phiếu vừa nhập 
# Sau khi chạy vòng for thì trong vòng for chúng ta cần nhập các biến theo đề bài
# Sau đó check từng biến và chuẩn hóa sao cho nó đúng với đề bài yêu cầu 
# Nếu không có phiếu thì chúng ta sẽ hiện ra thông báo và kết thúc chương trình 

# Viết code 

quantity_vote = int(input("Nhập số lượng phiếu: "))
if quantity_vote == 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
    exit()
for i in range(1,quantity_vote + 1):
    student = input(f"Nhập thông tin của học viên thứ {i}(Các thông tin cách nhau bởi dấu ' | '): ")
    info_student = student.split(" | ")
    if len(info_student) < 4:
        print("Dữ liệu không hợp lệ. Bỏ qua phiếu này")
        continue
    if "@" not in info_student[3]:
        print("Email không hợp lệ. Bỏ qua phiếu này")
        continue 
    if len(info_student[2]) < 5:
        print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
        continue
    print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
    name_student = info_student[0].title()
    course = info_student[1].title()
    id_student = info_student[2].upper()
    gmail_student = info_student[3].lower()
    authentication_code = id_student + "_" + course.upper()
    print(f"""Học viên: {name_student}
Khóa học: {course}
Mã sinh viên: {id_student}
Email: {gmail_student}
Mã xác nhận: {authentication_code}""")

