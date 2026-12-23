# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự | Không nhập thêm | Danh sách: `stt. mã | nhóm | ghế`; danh sách trống: `Không còn khách chờ` | Không có |
| 2. Check-in | Mã vé, nhóm, ghế (chuỗi) | `Đã check-in VJxxxx` | Mã sai; mã trùng; nhóm sai; ghế sai; ghế trùng |
| 3. Mời khách | Số k (chuỗi) | `Mời lên máy bay: mã, mã` | k=0, k > số khách, k không phải số |
| 4. Thoát | Không nhập thêm | `Còn n khách chờ. Tạm biệt!` | Lựa chọn khác 1-4: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

```text
Bắt đầu
  -> Tạo danh sách 6 hành khách mẫu
  -> In menu
  -> Nhập chọn
  -> Chọn 1: tạo bản chép đã xếp bằng insertion sort, hiển thị
  -> Chọn 2: chuẩn hóa mã, nhóm, ghế; kiểm tra; thêm nếu hợp lệ
  -> Chọn 3: kiểm tra k; lấy k đầu bản chép; xóa mã tương ứng khỏi danh sách gốc
  -> Chọn 4: in số khách còn lại và thoát
  -> Chọn sai: in thông báo rồi quay lại menu
```

## 3. Khóa so sánh ba tiêu chí

Tạo khóa `(rank, -row, letter)`:

- `rank` tăng từ Hỗ trợ đặc biệt (0), SkyBoss (1) đến Thường (2).
- `-row` làm hàng lớn (`row=31`) đứng trước hàng nhỏ (`row=12`) vì -31 < -12.
- `letter` A-F tăng dần để cùng hàng ghế A đứng trước F.
- Ví dụ: `(31F, Thường)` có khóa `(2,-31,F)`, `(31A, Thường)` có `(2,-31,A)` nên 31A đứng trước 31F.

So sánh tuple bằng thứ tự từ điển. Việc xem thứ tự không thay đổi danh sách gốc.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

```text
for i từ 1 đến n-1:
  key = phần tử i
  j = i-1
  while j >= 0 và khóa phần tử[j] > khóa key:
    dịch phần tử[j] sang j+1
    j = j-1
  đặt key vào j+1
```

Lưu đồ: nhập danh sách -> bắt đầu i=1 -> lấy key -> dịch phần tử trái lớn hơn khóa -> chèn key -> i++ -> hết danh sách -> danh sách đã xếp.

Chạy tay 6 hành khách mẫu:

| Bước | Phần tử đang chèn | Kết quả tiền tố |
|---|---|---|
| 1 | VJ1002 SkyBoss 2A | VJ1002 |
| 2 | VJ1003 Thường 31F | VJ1002, VJ1003 |
| 3 | VJ1004 Hỗ trợ 18B | VJ1004, VJ1002, VJ1003 |
| 4 | VJ1005 Thường 31A | VJ1004, VJ1002, VJ1003, VJ1005 |
| 5 | VJ1006 SkyBoss 1C | VJ1004, VJ1002, VJ1006, VJ1003, VJ1005 |

Kết quả cuối: `VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001`.
