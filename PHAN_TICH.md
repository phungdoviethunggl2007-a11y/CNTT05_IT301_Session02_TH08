# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lô voucher | Lựa chọn menu phụ (str), số voucher cần xem (int) | In danh sách voucher, tổng số voucher và tổng giá trị; hoặc in k voucher mới nhất trước | Lô rỗng: `Lô voucher đang trống.`; k không phải số nguyên dương: `Lỗi: Số voucher phải là số nguyên dương`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| 2. Phát thêm voucher | Mã voucher (str), giá trị (str) | Thêm voucher vào cuối lô và in mã, giá trị, số lượng voucher hiện tại | Mã sai: `Lỗi: Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ`; giá trị sai: `Lỗi: Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)` |
| 3. Kiểm tra mã trùng | Lựa chọn giải pháp (str) | In các mã trùng theo thứ tự tăng dần, kèm số lần xuất hiện | Không có mã trùng: `Không có mã trùng.`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| 4. Đo so sánh hai giải pháp | Không cần nhập | In bảng thời gian chạy của hai giải pháp với n = 1.000, 2.000, 4.000 | Nếu có lỗi nhập menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| 5. Thoát | Lựa chọn (str) | In `Đã khóa lô voucher. Tạm biệt!` và kết thúc chương trình | Lựa chọn menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo lô voucher bằng hàm `make_vouchers()`.
2. Hiển thị menu chính gồm 5 chức năng.
3. Nhận lựa chọn của người dùng.
4. Nếu chọn 1:
   - Hiển thị menu phụ.
   - Chọn xem toàn bộ hoặc xem k voucher gần nhất.
   - Nếu xem toàn bộ thì in danh sách và tổng giá trị.
   - Nếu xem gần nhất thì in voucher mới nhất trước.
5. Nếu chọn 2:
   - Nhập mã voucher và giá trị.
   - Gọi hàm `issue()` để kiểm tra dữ liệu.
   - Nếu hợp lệ thì thêm voucher vào cuối lô.
   - Nếu sai thì in thông báo lỗi và tiếp tục menu.
6. Nếu chọn 3:
   - Hiển thị menu chọn giải pháp.
   - Gọi `find_duplicates_v1()` hoặc `find_duplicates_v2()`.
   - In các mã trùng theo thứ tự tăng dần và số lần xuất hiện.
7. Nếu chọn 4:
   - Gọi `benchmark()` để đo thời gian chạy hai giải pháp.
   - In bảng kết quả.
8. Nếu chọn 5:
   - In thông báo kết thúc.
   - Dừng vòng lặp chương trình.
9. Nếu lựa chọn không hợp lệ thì thông báo lỗi và quay lại menu chính.

## 3. Hai giải pháp tìm mã trùng
### Giải pháp 1
**Ý tưởng:**
- Tạo danh sách chỉ chứa mã voucher.
- Duyệt từng mã trong danh sách.
- Dùng hàm `count()` để đếm số lần mã xuất hiện.
- Nếu mã xuất hiện từ 2 lần trở lên và chưa có trong kết quả thì thêm vào kết quả.
- Sắp xếp kết quả theo mã tăng dần.
**Minh họa:**
Danh sách mã ban đầu:
LZ8K2Q1A, LZ3M9P0B, LZ8K2Q1A, LZ7T4R2C, LZ3M9P0B, LZ1X5W6D, LZ8K2Q1A
Kết quả đếm:
- LZ3M9P0B: 2 lần
- LZ8K2Q1A: 3 lần
Kết quả trả về:
[("LZ3M9P0B", 2), ("LZ8K2Q1A", 3)]
**Mã giả:**
1. Tạo danh sách mã từ lô voucher.
2. Tạo danh sách kết quả rỗng.
3. Duyệt từng mã:
   - Đếm số lần xuất hiện bằng `count()`.
   - Nếu số lần lớn hơn 1 và mã chưa có trong kết quả thì thêm mã và số lần.
4. Sắp xếp kết quả theo mã.
5. Trả về kết quả.

**Độ phức tạp:**
- Mỗi lần `count()` phải duyệt danh sách: O(n).
- Thực hiện với n mã: O(n²).
- Bộ nhớ phụ: O(n).

### Giải pháp 2
**Ý tưởng:**
- Tạo một danh sách mã mới để không làm thay đổi lô voucher ban đầu.
- Sắp xếp danh sách mã theo thứ tự tăng dần.
- Duyệt danh sách đã sắp xếp.
- Các mã giống nhau sẽ đứng cạnh nhau.
- Đếm số lần xuất hiện liên tiếp.
- Nếu số lần lớn hơn 1 thì thêm vào kết quả.
**Minh họa:**
Sau khi sắp xếp:
LZ1X5W6D
LZ3M9P0B
LZ3M9P0B
LZ7T4R2C
LZ8K2Q1A
LZ8K2Q1A
LZ8K2Q1A
Kết quả:
- LZ3M9P0B: 2 lần
- LZ8K2Q1A: 3 lần
Kết quả trả về:
[("LZ3M9P0B", 2), ("LZ8K2Q1A", 3)]
**Mã giả:**
1. Tạo danh sách mã từ lô voucher.
2. Sắp xếp danh sách mã.
3. Tạo danh sách kết quả rỗng.
4. Duyệt danh sách từ đầu đến cuối:
   - Đặt số lần xuất hiện ban đầu bằng 1.
   - Đếm các mã giống nhau đứng liền kề.
   - Nếu số lần lớn hơn 1 thì thêm mã và số lần vào kết quả.
   - Chuyển đến mã tiếp theo chưa được đếm.
5. Trả về kết quả.
**Độ phức tạp:**
- Sắp xếp: O(n log n).
- Duyệt đếm: O(n).
- Tổng: O(n log n).
- Bộ nhớ phụ: O(n).
## 4. So sánh
| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n²), thời gian tăng nhanh khi n tăng | O(n log n), thời gian tăng chậm hơn |
| Bộ nhớ phụ | O(n) | O(n) |
| Độ dễ đọc | Dễ hiểu, dùng count() | Khó hơn một chút, phải sắp xếp và đếm |
| Dễ bảo trì | Code ngắn, dễ sửa | Nhiều bước hơn nhưng dễ kiểm tra |
| Phù hợp lô 200.000 mã | Không phù hợp, chạy rất chậm | Phù hợp, đáp ứng yêu cầu dưới 2 giây |

Phiên bản Python, máy đo:

- Python: 3.10 (theo số liệu mẫu đề bài)
- Máy đo: Máy soạn đề (số liệu tham khảo)

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---:|---:|
| 1.000 | 20.0 | 0.2 |
| 2.000 | 78.7 | 0.4 |
| 4.000 | 313.4 | 0.7 |

Lựa chọn và lý do:

Chọn giải pháp 2 vì có độ phức tạp O(n log n), tốc độ nhanh hơn giải pháp 1 khi số lượng voucher tăng. Với 200.000 voucher, giải pháp 2 có thể xử lý trong vòng 2 giây theo yêu cầu. Giải pháp 1 có độ phức tạp O(n²), thời gian tăng rất nhanh nên không phù hợp với lô voucher lớn.