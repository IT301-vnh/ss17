# Phân tích lỗi bảng Flash Sale

Các chỉ số bắt đầu từ 0. Ba mục đầu dùng mã gốc và thứ tự thêm món trong kịch bản.

## 1. Chạy tay khi thêm 89

Sau khi thêm tạm 89 vào cuối, j = 6 − 2 = 4.

| j | So sánh | Dịch từ ô → ô | Bảng sau bước này |
|---|---|---|---|
| 4 | 149 >= 89 đúng | 4 → 5 | [49, 79, 99, 99, 149, 149] |
| 3 | 99 >= 89 đúng | 3 → 4 | [49, 79, 99, 99, 99, 149] |
| 2 | 99 >= 89 đúng | 2 → 3 | [49, 79, 99, 99, 99, 149] |
| 1 | 79 >= 89 sai | Dừng | [49, 79, 99, 99, 99, 149] |

Hàm đặt 89 vào ô j + 1 = 2, thu được [49, 79, 89, 99, 99, 149] nhưng trả về 1.

## 2. Thêm 29

Sau hai lượt thêm 89 và 99, bảng là [49, 79, 89, 99, 99, 99, 149].
Với j lần lượt từ 6 xuống 1, hàm dịch 149, 99, 99, 99, 89 và 79 sang phải một ô.
Khi j = 0, điều kiện `j > 0` sai nên hàm bỏ qua 49 và đặt 29 vào ô 1.
Kết quả là [49, 29, 79, 89, 99, 99, 99, 149]. Hàm trả về 0 nên nếu chỉ kiểm tra giá trị trả về sẽ bỏ sót lỗi.

## 3. Thêm 99 khi đã có hai món 99

Sau lượt thêm 89, hai món 99 cũ ở ô 3 và 4. Dòng 6 dùng `board[j] >= price` nên dịch cả 149 và hai món 99. Hàm dừng ở 89 (j = 2), đặt món mới vào ô 3 và trả về 2.
Dùng `>` thì chỉ 149 bị dịch. Món mới vào ô 5, sau cả hai món cũ. Các con số trên bảng giống nhau ở cả hai cách, nên cần kiểm tra vị trí chèn.

## 4. Lỗi vị trí trả về

Dòng 10 trả về j trong khi dòng 9 ghi giá vào ô j + 1. Với bảng trống, sau append độ dài là 1 nên j = 1 − 2 = −1. Vòng lặp không chạy. Hàm ghi vào ô 0 nhưng trả về −1. Sửa thành `return j + 1`.

## 5. Ba lỗi và dữ liệu nhỏ nhất làm lộ từng lỗi

| Lỗi | Dòng gốc | Dữ liệu và biểu hiện |
|---|---|---|
| Bỏ qua ô 0 | 6, đổi j > 0 thành j >= 0 | [2] thêm 1 cho [2, 1] thay vì [1, 2]. |
| Dịch cả giá bằng nhau | 6, đổi >= thành > khi so giá | [1, 2] thêm 2 đặt món mới ở ô 1 thay vì 2. Với mã gốc cần hai món vì ô 0 bị bỏ qua. Nếu đã sửa điều kiện chỉ số, chỉ cần [2] thêm 2. |
| Trả về lệch một ô | 10, trả về j + 1 | [] thêm 1 trả về −1 thay vì 0. |

## 6. Số phép so sánh khi thêm một món

Chỉ đếm phép so sánh giá, không tính kiểm tra chỉ số. Bảng trống cần 0 lần.
Với n ≥ 1, ít nhất 1 lần khi giá mới lớn hơn hoặc bằng giá cuối. Nhiều nhất n lần khi giá mới nhỏ hơn mọi giá cũ vì phải dịch cả n món. Nếu dịch n − 1 món rồi dừng khi so với ô 0 thì cũng cần n lần.

## 7. So với xếp lại cả bảng

Gọi C là số lần so giá ở lượt chèn cuối. Với n ≥ 1, Insertion Sort chạy lại từ đầu cần n − 1 lần so sánh trên phần đã xếp, sau đó cần C lần cho món mới. Chèn trực tiếp chỉ cần C lần, tiết kiệm n − 1 lần. Ví dụ với 5 món và thêm 89, hai cách lần lượt cần 8 và 4 lần. Bảng trống thì cả hai đều không so giá.

## 8. Năm bộ dữ liệu thử độc lập

| Trường hợp | Bảng ban đầu và giá thêm | Bảng và vị trí mong đợi | Kết quả chạy thật |
|---|---|---|---|
| Trống | [] thêm 59 | [59], ô 0 | [59], ô 0 |
| Rẻ nhất | [49, 79] thêm 29 | [29, 49, 79], ô 0 | [29, 49, 79], ô 0 |
| Đắt nhất | [49, 79] thêm 199 | [49, 79, 199], ô 2 | [49, 79, 199], ô 2 |
| Trùng giá | [49, 99, 99, 149] thêm 99 | [49, 99, 99, 99, 149], ô 3 | [49, 99, 99, 99, 149], ô 3 |
| Ở giữa | [49, 79, 99, 149] thêm 89 | [49, 79, 89, 99, 149], ô 2 | [49, 79, 89, 99, 149], ô 2 |
