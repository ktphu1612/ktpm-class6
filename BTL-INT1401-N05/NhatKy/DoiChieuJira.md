# Đối chiếu báo cáo lỗi · N05

Đinh Văn Thanh phụ trách Jira. Dùng phiên bản 2.3.0 (27). Trước khi tạo ticket, tìm theo mã BUG và triệu chứng. Điền khóa và URL thật tại sheet 11 cột T, giữ mã cũ. Chưa có thông tin xác nhận đã tạo ticket trong hồ sơ này.

| Mã nhóm và mã gốc | Yêu cầu, ca | Mức độ và hướng xử lý | Bằng chứng |
|---|---|---|---|
| BUG-01 | YC-36, TC-26 | Hoãn. Hỏi phạm vi máy thiếu GMS. | [Ảnh](../anh/BUG-01.png) · [Log](../BangChung/A48376/L1/BUG-01.txt) |
| BUG-02 · BUG-A48942-01 | YC-20, TC-38 | Nghiêm trọng, ưu tiên Cao. BTL14, chọn thẻ Backpack xanh thứ hai ở Products A–Z. Kỳ vọng mở chi tiết, thực tế ứng dụng dừng. | [Trước khi chạm](../BangChung/A48942/R2/TC-38-before.png) · [Sau khi chạm](../anh/BUG-02.png) · [Log dòng 156](../BangChung/A48942/R2/TC-38-crash.txt) |
| BUG-03 · BUG-A48268-01 | YC-27, TC-49 và TC-66 | Cao. Gõ 1320 rồi mở Review thấy Exp: 1. Phiên khác hiển thị 01/20. Xác minh quy tắc hạn trước khi kết luận. | [TC-49](../BangChung/A48268/L1/TC-49.json) · [TC-66](../BangChung/A48268/L1/TC-66.json) · [Ảnh hạn đã qua](../anh/TC-66-L1.png) |
| BUG-04 · BUG-A48268-02 | YC-27, TC-69 | Trung bình. Nhập mã hai chữ số vẫn tới Review. Cần xác nhận độ dài tối thiểu. | [JSON đầu vào](../BangChung/A48268/L1/TC-69.json) · [Review](../anh/BUG-04.png) |

Dùng các cột G–L trên sheet 11 để ghi thiết bị, phiên bản, tiền điều kiện, thao tác, quan sát và căn cứ. Chỉ bổ sung báo cáo tự động khi kiểm tra đúng mã và thời điểm. Hai báo cáo thẻ thuộc môi trường thử, chưa có căn cứ suy rộng sang thanh toán thật.
