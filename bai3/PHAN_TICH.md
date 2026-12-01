 Phân tích đầu vào và đầu ra
Hàm parse_hour(text)
- Đầu vào: Một chuỗi thời gian có định dạng HH:MM.
- Đầu ra: Trả về giờ dưới dạng số nguyên từ 0 đến 23 nếu thời gian hợp lệ.
- Nếu chuỗi sai định dạng, giờ ngoài khoảng 00–23 hoặc phút ngoài khoảng 00–59 thì trả về None.
- Ví dụ:
  - "09:05" → 9
  - " 20:15 " → 20
  - "24:10" → None
  - "07:60" → None
  - "9:05" → None
Hàm count_by_hour(times)
- Đầu vào: Danh sách các chuỗi thời gian đặt hàng.
- Đầu ra: Một bộ gồm danh sách 24 phần tử đếm số đơn theo từng giờ và số dòng không hợp lệ.
- Ví dụ: Nếu có 3 đơn lúc 20 giờ thì counts[20] = 3.
Hàm peak_hour_message(times)
- Đầu vào: Danh sách thời gian đặt hàng.
- Đầu ra: Chuỗi thông báo giờ có nhiều đơn hàng nhất và số dòng lỗi.
- Nếu nhiều giờ có số đơn bằng nhau thì chọn giờ sớm nhất.
- Nếu không có đơn hợp lệ thì thông báo chưa có đơn hàng hợp lệ.
 Vì sao chỉ cần 24 bộ đếm?
Một ngày chỉ có 24 giờ, từ 00 đến 23. Vì vậy, ta chỉ cần một danh sách gồm 24 phần tử để lưu số lượng đơn hàng của từng giờ.

Khi gặp một thời gian hợp lệ, chương trình lấy giờ và tăng bộ đếm tương ứng lên 1. Nếu thời gian không hợp lệ thì tăng biến invalid_count.

Không cần lưu lại toàn bộ đơn hàng hoặc sắp xếp danh sách vì mục tiêu chỉ là đếm số đơn theo từng giờ.