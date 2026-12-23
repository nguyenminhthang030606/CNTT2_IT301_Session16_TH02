# Phân tích và thiết kế: lô thuốc Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lô | Không | Danh sách theo hạn dùng | Không |
| Nhập lô | Mã, tên, hạn dùng (str) | Đã nhập lô | Mã trống, mã trùng, tên trống, ngày sai |
| Xuất lô | Không | Đã xuất lô | Lỗi: Kho trống |
| Lô hết hạn | Ngày (str) | Danh sách lô hết hạn | Ngày sai hoặc không có lô hết hạn |
| Thoát | Không | Kết thúc chương trình | Không |

## 2. Luồng chương trình

- Khởi tạo danh sách lô mẫu.
- Hiển thị menu và nhập lựa chọn.
- Kiểm tra dữ liệu.
- Thực hiện chức năng hoặc báo lỗi.
- Quay lại menu đến khi chọn 5.

## 3. So sánh ngày dạng chuỗi

YYYY-MM-DD so sánh theo năm, tháng rồi ngày
nên đúng thứ tự thời gian.

Ví dụ: 2026-03-15 < 2026-12-01.

DD/MM/YYYY so sánh ngày trước nên có thể sai:
01/12/2026 < 15/03/2026 khi so chuỗi.

## 4. Insertion sort: giải thuật, lưu đồ, số phép so sánh

Giải thuật:
- Sao chép từng lô.
- Lấy phần tử tại vị trí i làm key.
- Dịch các phần tử lớn hơn key sang phải.
- Chèn key vào vị trí phù hợp.
- Nếu cùng hạn dùng thì so sánh mã lô.

Lưu đồ:

Bắt đầu
   |
Sao chép danh sách
   |
Lấy key
   |
Dịch phần tử lớn hơn key
   |
Chèn key
   |
Còn phần tử? -- Có --> Lấy key tiếp theo
   |
 Không
   |
Trả kết quả

| Trường hợp | Số phép so sánh | Big-O |
|---|---|---|
| Đã xếp | n-1 | O(n) |
| Gần xếp xong, 3001 lô như bẫy 5 | 3000 đến 5999 | O(n) |
| Xếp ngược | n*(n-1)/2 | O(n^2) |

Với 3001 lô xếp ngược: 4501500 phép so sánh.

Bộ nhớ phụ: O(n) do sao chép danh sách.