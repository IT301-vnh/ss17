# Phân tích công cụ đo sắp xếp

## 1. Đầu vào và đầu ra

| Hàm | Đầu vào | Kết quả và trường hợp đặc biệt |
|---|---|---|
| `make_data` | Loại, số giá n, seed mặc định 15 | List n giá khác nhau. Cùng tham số cho cùng kết quả. Với n < 2, bỏ qua đổi chỗ kề nhau. Loại lạ báo `ValueError` với nội dung `Loại dữ liệu không hợp lệ: <loại>`. |
| `count` | Tên thuật toán và list giá | Số nguyên đếm mọi lần so giá. List gốc giữ nguyên. List rỗng hoặc có một món cho 0. Tên lạ báo `ValueError` với nội dung `Thuật toán không hợp lệ: <tên>`. |
| `growth` | Thuật toán, loại, n | Chuỗi số đếm ở n, 2n và tỉ lệ làm tròn hai chữ số. Nếu n < 2, trả `Không đủ dữ liệu` trước khi đo. |
| `recommend` | Số giá n | List bốn chuỗi theo thứ tự xáo trộn, gần xếp xong, đã xếp, xếp ngược. Hòa hai thuật toán thì nối bằng `hoặc` theo thứ tự Selection, Bubble, Insertion. Hòa cả ba thì ghi `như nhau`, kể cả khi n là 0 hoặc 1. |

## 2. Quy trình đo

1. **B1 — Chọn phép toán.** `count` chỉ đếm so sánh giữa hai giá, gồm cả lần so sai làm vòng dịch dừng.
2. **B2 — Chuẩn bị dữ liệu.** `make_data` tạo đủ bốn dạng từ cùng tập giá cho mỗi n và seed.
3. **B3 — Đặt bộ đếm.** Các hàm sắp xếp mà `count` gọi tăng bộ đếm ngay trước mỗi phép so giá.
4. **B4 — Chạy và ghi số đo.** `recommend` dùng cùng đầu vào cho cả ba thuật toán và ghi số đếm từng loại.
5. **B5 — Gấp đôi kích thước.** `growth` đo cùng thuật toán và loại ở n, 2n rồi tính tỉ lệ.
6. **B6 — Kết luận.** `recommend` chọn số đếm nhỏ nhất. Đọc thêm tỉ lệ từ `growth` để nhận biết xu hướng tăng.

## 3. Tính lặp lại và bảo toàn đầu vào

`random.Random(seed)` tạo bộ sinh riêng, nên các lệnh ngẫu nhiên ở nơi khác không làm thay đổi kết quả. `random.sample` dùng trạng thái chung và phụ thuộc vào các lần gọi trước. Năm lượt đổi cặp kề nhau dùng bộ sinh riêng với seed + 1.

`count` sắp xếp trên bản chép vì cả ba thuật toán đều ghi lại các vị trí trong list. Nhờ vậy, dữ liệu của người gọi giữ nguyên và các thuật toán đều được đo trên cùng thứ tự ban đầu.

## 4. Chạy tay với [13, 10, 14]

| Thuật toán | Các phép so theo thứ tự | Tổng |
|---|---|---|
| Selection | 10 < 13 đúng, 14 < 10 sai. Đổi 10 lên đầu. Tiếp theo 14 < 13 sai. | 3 |
| Bubble | 13 > 10 đúng, đổi chỗ. 13 > 14 sai. Lượt sau 10 > 13 sai, dừng. | 3 |
| Insertion | 13 ≤ 10 sai, dịch 13 rồi chèn 10 vào đầu. 13 ≤ 14 đúng, dừng dịch và giữ 14 ở cuối. | 2 |

## 5. Kết luận gửi nhóm

Các số dưới đây theo thứ tự Selection / Bubble / Insertion.

| Loại dữ liệu | Số đo ở n = 100 | Lựa chọn theo số phép so sánh |
|---|---|---|
| Xáo trộn | 4950 / 4830 / 2388 | Insertion trên mẫu đo |
| Gần xếp xong | 4950 / 294 / 104 | Insertion |
| Đã xếp | 4950 / 99 / 99 | Bubble hoặc Insertion |
| Xếp ngược | 4950 / 4950 / 4950 | Như nhau |

Selection tăng từ 4950 lên 19900 (×4.02), phù hợp với công thức n(n − 1)/2. Insertion trên dữ liệu gần xếp xong tăng từ 104 lên 204 (×1.96), phù hợp với tăng tuyến tính khi chỉ có tối đa năm nghịch thế do năm lần đổi chỗ kề nhau. Insertion vẫn có trường hợp xấu nhất bậc hai.

## 6. Kiểm tra các bẫy

| Đầu vào | Mong đợi | Kết quả chạy thật |
|---|---|---|
| Tạo xáo trộn n=5 hai lần | ([988, 213, 11, 533, 753], True) | ([988, 213, 11, 533, 753], True) |
| Đếm Bubble và đọc lại list đầu vào | (9, [988, 213, 11, 533, 753]) | (9, [988, 213, 11, 533, 753]) |
| Thuật toán heap | ValueError(Thuật toán không hợp lệ: heap) | ValueError(Thuật toán không hợp lệ: heap) |
| Loại ngẫu nhiên | ValueError(Loại dữ liệu không hợp lệ: ngẫu nhiên) | ValueError(Loại dữ liệu không hợp lệ: ngẫu nhiên) |
| Khuyến nghị khi đã xếp, n=100 | đã xếp: 4950 / 99 / 99 -> Bubble hoặc Insertion | đã xếp: 4950 / 99 / 99 -> Bubble hoặc Insertion |
| Khuyến nghị khi xếp ngược, n=100 | xếp ngược: 4950 / 4950 / 4950 -> như nhau | xếp ngược: 4950 / 4950 / 4950 -> như nhau |
| Đếm Insertion trên [] và Bubble trên [7] | (0, 0) | (0, 0) |
| Đo tăng trưởng Bubble, n=1 | Không đủ dữ liệu | Không đủ dữ liệu |

## 7. Độ phức tạp thời gian

| Hàm hoặc thuật toán | Tốt nhất | Xấu nhất |
|---|---|---|
| count với Selection | Θ(n²) | Θ(n²) |
| count với Bubble dừng sớm | Θ(n) | Θ(n²) |
| count với Insertion | Θ(n) | Θ(n²) |
| recommend(n) | Θ(n²) | Θ(n²) |

Mỗi lượt `count` tốn thêm Θ(n) thời gian và bộ nhớ để sao chép list. `recommend` thực hiện số lượt đo cố định trên bốn loại dữ liệu, luôn có Selection, và việc chuẩn bị dữ liệu bằng Insertion cũng có cận trên O(n²).
