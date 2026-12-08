# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lộ trình | Không cần nhập | In danh sách điểm dừng theo thứ tự, đánh số từ 1 | Lộ trình rỗng: thông báo lộ trình chưa có điểm dừng |
| Chèn điểm dừng | Vị trí (int), tên điểm (str) | Chèn điểm vào vị trí yêu cầu, in số điểm phải dịch | Vị trí sai: `Lỗi: Vị trí phải từ 1 đến n+1`; vị trí không phải số nguyên: báo nhập số nguyên; tên rỗng hoặc quá 40 ký tự: `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự` |
| Xóa điểm dừng | Vị trí (int) | Xóa điểm và in tên điểm đã xóa cùng số điểm phải dịch | Lộ trình rỗng hoặc vị trí sai: `Lỗi: Vị trí phải từ 1 đến n`; vị trí không phải số nguyên: báo nhập số nguyên |
| Đảo ngược lộ trình | Không cần nhập | Đảo ngược thứ tự các điểm, in số lần đổi chỗ | Lộ trình rỗng: không có điểm để đảo |
| Xoay lộ trình | Vị trí bắt đầu k (int) | Đưa điểm thứ k lên đầu, giữ nguyên thứ tự các điểm còn lại | Vị trí sai: `Lỗi: Vị trí phải từ 1 đến n`; vị trí không phải số nguyên: báo nhập số nguyên |
| Thoát | Lựa chọn 5 | In lời chào và kết thúc chương trình | Không có |

Các trường hợp nhập sai menu chính và menu phụ phải thông báo lỗi và cho phép người dùng nhập lại, không làm chương trình bị dừng.

## 2. Luồng chương trình

1. Khởi tạo lộ trình bằng hàm `make_route()`.
2. Hiển thị menu chính gồm 5 chức năng.
3. Nhận lựa chọn từ người dùng.
4. Xử lý theo chức năng:
   - Chọn 1: Duyệt list và hiển thị các điểm dừng theo thứ tự.
   - Chọn 2: Nhập vị trí và tên điểm, kiểm tra dữ liệu rồi gọi `insert_stop()`.
   - Chọn 3: Nhập vị trí, gọi `remove_stop()` và hiển thị kết quả.
   - Chọn 4: Hiển thị menu phụ:
     - Chọn 1: Gọi `reverse_route()` để đảo ngược lộ trình.
     - Chọn 2: Nhập k, gọi `rotate_route()` để xoay lộ trình.
   - Chọn 5: Kết thúc chương trình.
5. Nếu dữ liệu nhập không hợp lệ, thông báo lỗi và quay lại menu phù hợp.
6. Nếu thao tác thành công, tiếp tục hiển thị menu chính.

## 3. Số điểm phải dịch

Gọi n là số điểm dừng ban đầu, i là vị trí thao tác (đánh số từ 1).

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---:|---:|---:|---|
| Chèn | n điểm | n - i + 1 điểm | 0 điểm | O(n) |
| Xóa | n - 1 điểm | n - i điểm | 0 điểm | O(n) |

Giải thích:

- **Chèn:** Phải dịch các điểm từ cuối về vị trí chèn để tạo chỗ trống. Chèn đầu phải dịch toàn bộ n điểm, chèn cuối không phải dịch.
- **Xóa:** Phải dịch các điểm phía sau sang trái để lấp vị trí bị xóa. Xóa đầu phải dịch n - 1 điểm, xóa cuối không phải dịch.

Các thao tác chèn và xóa đều sử dụng vòng lặp, không dùng `insert()` hoặc `pop(i)`.

## 4. Xoay bằng ba lần đảo

Lộ trình ban đầu:

`[Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền]`

Với k = 3, cần đưa điểm thứ 3 lên đầu.

| Bước | Lộ trình sau bước |
|---|---|
| Ban đầu | Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền |
| Đảo đoạn đầu | Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền |
| Đảo đoạn sau | Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà |
| Đảo cả list | Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành |

**Vì sao ba lần đảo cho kết quả đúng?**

Gọi A là đoạn đứng trước điểm thứ k và B là đoạn bắt đầu từ điểm thứ k.

- Ban đầu: A + B.
- Đảo A: reverse(A) + B.
- Đảo B: reverse(A) + reverse(B).
- Đảo cả list: B + A.

Kết quả là các điểm trước k được chuyển xuống cuối, các điểm vẫn giữ nguyên thứ tự ban đầu.

**Số lần đổi chỗ:**

Với n điểm và vị trí bắt đầu k:

- Đảo đoạn đầu: `floor((k - 1) / 2)` lần.
- Đảo đoạn sau: `floor((n - k + 1) / 2)` lần.
- Đảo toàn bộ: `floor(n / 2)` lần.

Tổng số lần đổi chỗ:

`floor((k - 1) / 2) + floor((n - k + 1) / 2) + floor(n / 2)`.

Với n = 5, k = 3:

`1 + 1 + 2 = 4` lần đổi chỗ.

**Bộ nhớ phụ:**

- Cách đảo ba đoạn: O(1), chỉ sử dụng biến tạm để đổi chỗ, không tạo list mới.
- Cách cắt lát để xoay list: O(n), cần tạo list mới chứa các phần tử.

**Kết luận:**

Thuật toán đảo ba đoạn có độ phức tạp thời gian O(n), bộ nhớ phụ O(1). Thuật toán phù hợp với lộ trình có hàng trăm nghìn điểm dừng vì thao tác trực tiếp trên list ban đầu, không tạo thêm list có kích thước lớn.
