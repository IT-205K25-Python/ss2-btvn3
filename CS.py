# (1) Phân tích và thiết kế giải pháp (Bắt buộc)
# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào và định dạng đầu ra.
# Input: Tên bệnh nhân: String, Tuổi: Int
# Output: Tên: String, Tuổi: Int, và kết quả phân luồng: String

# Đề xuất giải pháp: Sử dụng cấu trúc điều kiện (if-elif-else), điều kiện lồng nhau hoặc toán tử logic để vừa kiểm tra lỗi vừa phân luồng.
# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả lưu đồ luồng chương trình (kiểm tra lỗi → phân luồng → in phiếu).
# Luồng hoạt động của chương trình
# B1: Sử dụng câu lệnh điều kiện if else để kiểm tra xem giá trị input ở ô tên có phải là chuỗi rỗng hoặc toàn khoảng trắng không.
# Nếu vi phạm thì in thông báo lỗi và không in phiếu
# B2: Sử dụng if else để kiểm tra tuổi < 0 và tuổi > 150 nếu vi phạm thì in thông báo lỗi và không in phiếu
# B3: Nếu đã đúng hết dữ liệu thì sử dụng if elif else để check tuổi để phân luồng cho người trẻ người già và người lớn
# B4: Khi đã phân luồng xong thì in phiếu với đầy đủ các thông tin kể cả phân luồng.

# (2) Triển khai code
# Viết source code Python hoàn chỉnh.
# Xử lý triệt để các trường hợp lỗi (Edge cases):
# Tên bệnh nhân bỏ trống hoặc chỉ toàn khoảng trắng.
# Tuổi âm hoặc tuổi không hợp lý (> 150).
# Nếu phát hiện dữ liệu không hợp lệ → In cảnh báo lỗi và không in phiếu khám.
# Code phải chạy đúng với các kịch bản kiểm thử (test cases).
patient_name = input("Nhập vào tên bệnh nhân: ")
patient_age = int(input("Nhập vào tuổi bệnh nhân: "))
is_error = False

if(patient_name == ""):
    print("Lỗi không nhập tên !!!")
    is_error = True
elif(patient_name.strip() == ""):
    print("Lỗi tên chỉtoàn khoảng trắng")
    is_error = True

if(patient_age >= 150):
    print("Lỗi nhập tuổi vô lý lớn hơn 150 !!!")
    is_error = True
elif(patient_age < 0):
    print("Lỗi nhập tuổi nhỏ hơn 0")
    is_error = True


if(is_error):
    if(patient_age < 6): 
        result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif(patient_age >= 80):
        result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    else:
        result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."


