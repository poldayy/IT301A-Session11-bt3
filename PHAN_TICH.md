# Phân tích hệ thống mẫu in Sapo

## Input / Output
| Chức năng | Input | Output |
|---|---|---|
| Xem | Lựa chọn 1 | Danh sách mẫu đánh số |
| Thêm | Chuỗi mẫu | Thêm nếu hợp lệ; nếu sai báo lỗi, không đổi danh sách |
| Kiểm tra | Chế độ 1 hoặc 2, chuỗi mẫu | Đúng/sai hoặc thông báo chi tiết |
| Thoát | Lựa chọn 4 | Kết thúc |

Mẫu trống hoặc quá 200 ký tự bị từ chối. Menu sai báo lỗi và quay về menu chính. Ngoặc trong nháy kép bị bỏ qua. Ngoặc đóng thừa hoặc sai loại báo ngay; cuối chuỗi kiểm tra nháy chưa đóng rồi đến ngoặc mở trên đỉnh stack.

## Luồng xử lý
1. Bỏ khoảng trắng hai đầu, kiểm tra độ dài.
2. Duyệt từng ký tự, đếm vị trí từ 1. Gặp nháy kép thì bật/tắt trạng thái trích dẫn, lưu vị trí mở.
3. Ngoài nháy kép: đẩy ngoặc mở và vị trí vào stack; gặp ngoặc đóng thì kiểm tra đỉnh. Nếu rỗng hoặc không khớp, trả lỗi ngay; nếu khớp thì pop.
4. Cuối chuỗi: báo nháy chưa đóng nếu có, nếu không thì báo ngoặc mở gần cuối nhất nếu stack còn phần tử. Ngược lại hợp lệ.
5. CLI lặp menu đến khi chọn thoát. Hàm nghiệp vụ không nhập xuất trực tiếp.

## Chạy tay (đáy → đỉnh)
| Mẫu | Vị trí | Ký tự | Stack sau xử lý |
|---|---:|---|---|
| Giảm (10%] | 6 | ( | [( (, 6 )] |
| Giảm (10%] | 10 | ] | Không đổi; lỗi không khớp với ( tại 6 |
| ([)] | 1 | ( | [( (, 1 )] |
| ([)] | 2 | [ | [( (, 1 ), ( [, 2 )] |
| ([)] | 3 | ) | Không đổi; lỗi không khớp với [ tại 2 |

Ký tự ] cuối của ([)] không được xử lý vì đã trả lỗi ở vị trí 3. Đếm số ngoặc không đủ vì mỗi loại có thể cân bằng về số lượng nhưng thứ tự lồng nhau sai.

## Big-O
Với n ký tự, duyệt tối đa n lần; push, pop, peek đều O(1). Thời gian O(n), bộ nhớ phụ O(n), lớn nhất khi tất cả ký tự là ngoặc mở ngoài nháy kép. Với giới hạn đề bài, tối đa 200 node. Ví dụ a)( báo lỗi tại 2; {[( báo ngoặc tại 3; `"{" "}"` hợp lệ.

## Giới hạn bản dựng
Không có starter hoặc docstring gốc. Quy ước check_template trả tuple (bool, str), các thông báo không có mẫu nguyên văn được tự đặt. Bộ kiem_tra.py là bộ kiểm thử tự xây dựng, không phải bộ chấm gốc. Mã được tạo với hỗ trợ AI.
