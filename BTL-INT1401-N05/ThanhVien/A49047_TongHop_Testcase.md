# Tổng hợp kiểm thử — A49047 (Lê Văn Việt)

**Hệ thống:** My Demo App — Android

**Phiên bản:** 2.3.0 build 27

**APK:** `mda-2.3.0-27.apk`

**Thành viên phụ trách:** Lê Văn Việt

**Phạm vi:** Đánh giá, WebView, vị trí

**Mã kiểm thử:** TC-54 đến TC-71

**Ngày dữ liệu L1 gần nhất:** 16/12/2026–17/12/2026

**Nguồn đối chiếu:** [A49047.xlsx](A49047.xlsx), [test_extras.py](../kichban_tu_dong/test_extras.py), [thư mục bằng chứng](../BangChung/A49047/)

---

## 1. KẾ HOẠCH KIỂM THỬ

### 1. Mục tiêu

Xác minh ba cụm chức năng được phân công: đánh giá sản phẩm bằng sao, WebView với URL rỗng/HTTP/HTTPS và quyền/dịch vụ vị trí trên Android.

### 2. Phạm vi sẽ kiểm thử

| Mã YC | Cụm chức năng | Nội dung |
|---|---|---|
| YC-31 | Đánh giá | Gửi đánh giá bằng sao |
| YC-32 | Đánh giá | Đóng hộp thoại phản hồi |
| YC-33 | WebView | Từ chối chuỗi URL rỗng hoặc không HTTPS |
| YC-34 | WebView | Mở trang HTTPS hợp lệ |
| YC-35 | Vị trí | Yêu cầu và ghi nhận trạng thái quyền vị trí |
| YC-36 | Vị trí | Xử lý khi dịch vụ vị trí không khả dụng |

### 3. Phạm vi không kiểm thử

- Giao dịch thanh toán và QR thực tế không thuộc phạm vi A49047.
- Không kiểm chứng nghiệp vụ OAuth hoặc tài khoản bên ngoài.
- Không xem là lỗi cho đến khi YC-36 được chủ hệ thống xác nhận.
- TC-61/TC-62 yêu cầu AVD Android 14 Google APIs; không thay thế bằng điện thoại Android 15/API 35 khi đánh giá kết quả.
- TC-58 không kết luận mức bị lỗi nếu nguyên nhân chỉ là DNS/mạng.

### 4. Mức kiểm thử

- Kiểm thử chức năng/hệ thống trên ứng dụng Android.
- Kiểm thử hộp đen tự động bằng Appium + pytest.
- Kiểm thử hộp trắng: chưa có dữ liệu hàm/bộ hàm cụ thể trong sheet 07 phần B của workbook A49047.

### 5. Kỹ thuật hộp đen

- Lớp tương đương.
- Giá trị biên.
- Kiểm tra trạng thái màn hình và quyền Android.
- Kiểm tra chuyển trạng thái Start/Stop Observing.

### 6. Kỹ thuật hộp trắng

- Chưa ghi hàm, đồ thị luồng, độ phủ câu lệnh hoặc độ phủ nhánh trong workbook.
- Vì chưa có số đo từ công cụ, không đưa ra tỷ lệ độ phủ hộp trắng cho thành viên A49047.

### 7. Môi trường

- Thiết bị áp dụng cho lượt gần nhất: CPH2531, Android 15/API 35.
- APK: `mda-2.3.0-27.apk`, 2.3.0 build 27.
- Python 3.12.
- pytest 8.4.2.
- Appium-Python-Client 6.0.8.
- UiAutomator2 8.7.0.
- TC-61/TC-62 cần AVD Android 14 Google APIs có Google Play Services.

### 8. Dữ liệu kiểm thử

- Đánh giá: mức 1 sao và 5 sao.
- WebView: chuỗi rỗng, `http://example.com`, `https://example.com`.
- Vị trí: tọa độ giả lập Google APIs; trạng thái quyền được cấp/từ chối.
- Không sử dụng dữ liệu cá nhân thật.

### 9. Công cụ

- Appium.
- pytest.
- UiAutomator2.
- ADB.
- Screenshot và JSON bằng chứng.

### 10. Tiêu chuẩn bắt đầu

- Ứng dụng đã cài.
- Máy/thiết bị được kết nối.
- Bắt đầu từ Catalog hoặc trạng thái được phục hồi.
- Quyền vị trí ở trạng thái phù hợp với từng ca.
- Có cấu hình môi trường `ANDROID_SERIAL` khi chạy tự động.

### 11. Tiêu chuẩn tạm dừng

- Thiết bị không khởi tạo được Appium session.
- Android không hiển thị trạng thái quyền/ứng dụng dừng ngoài dự kiến.
- Lỗi mạng làm không thể phân biệt URL HTTP/DNS.
- Thiết bị không có Google APIs/GMS cần thiết cho TC-61/TC-62.

### 12. Tiêu chuẩn hoàn thành

- Tất cả ca được thiết kế có tiền điều kiện, bước, dữ liệu và kết quả mong đợi.
- Tất cả ca ưu tiên Cao đã có lượt chạy được ghi.
- Kết quả bị chặn được ghi riêng, không kết luận là đạt hoặc không đạt.
- Tất cả kết quả có ảnh/JSON bằng chứng.
- Khi lỗi được sửa, phải chạy lại và ghi thêm lượt mới, không sửa dòng L1 cũ.

### 13. Phân công và lịch

| Công việc | Người phụ trách | Thời gian |
|---|---|---|
| Đặc tả YC-31–YC-36 | Lê Văn Việt | 16/12/2026 |
| Thiết kế KB-18–KB-20 và TC-54–TC-71 | Lê Văn Việt | 16/12/2026 |
| Viết KBA-13 | Lê Văn Việt | 16/12/2026 |
| Chạy và ghi bằng chứng L1 | Lê Văn Việt | 16/12/2026–17/12/2026 |

### 14. Rủi ro

| Rủi ro | Phòng ngừa | Xử lý |
|---|---|---|
| Quyền Android đã được cấp trước | Kiểm tra `dumpsys package` trước khi chạy | Thu hồi quyền và ghi rõ lượt bị chặn |
| Thiếu Google Play Services | Kiểm tra GMS và phiên bản Android | Chỉ chạy TC-61/TC-62 trên AVD Google APIs |
| DNS/mạng không ổn định | Tách lỗi xác thực khỏi lỗi mạng | Ghi “Bị chặn do DNS”, không kết luận HTTP |
| Quyền bị khóa `USER_FIXED` | Ghi trạng thái Android trước khi chạy | Chuyển sang TC-71 khác; không giả lập đạt |
| YC-31/YC-32 thiếu yêu cầu chính thức | Trỏ căn cứ về quan sát và nguồn APK | Hỏi chủ hệ thống trước khi kết luận lỗi |

### 15. Sản phẩm nộp

- Workbook [A49047.xlsx](A49047.xlsx).
- Mã nguồn [test_extras.py](../kichban_tu_dong/test_extras.py).
- Bằng chứng trong [BangChung/A49047](../BangChung/A49047/).
- Tài liệu tổng hợp này.

---

## 2. KỊCH BẢN KIỂM THỬ (TEST SCENARIO)

| Mã KB | Cụm chức năng | Tên kịch bản | Tình huống kiểm tra | YC liên quan | Kỹ thuật | Số ca dự kiến | Số ca đã viết | Độ ưu tiên |
|---|---|---|---|---|---|---:|---:|---|
| KB-18 | Đánh giá | Kiểm thử đánh giá sản phẩm | Kiểm tra mức sao và đóng hộp thoại phản hồi | YC-31, YC-32 | Lớp tương đương và trạng thái màn hình | 3 | 3 | Cao |
| KB-19 | WebView | Kiểm thử WebView | Kiểm tra URL rỗng, HTTP và HTTPS | YC-33, YC-34 | Lớp tương đương, miền hợp lệ/không hợp lệ | 3 | 3 | Cao |
| KB-20 | Vị trí | Kiểm thử vị trí | Kiểm tra cấp/từ chối quyền và theo dõi vị trí | YC-35, YC-36 | Quyền Android và trạng thái theo dõi | 4 | 4 | Cao |

---

## 3. PHÂN TÍCH LỚP TƯƠNG ĐƯƠNG VÀ GIÁ TRỊ BIÊN

| Mã PT | Mã YC | Điều kiện đầu vào | Miền hợp lệ | Miền không hợp lệ | Giá trị biên | Giá trị đại diện | Ca tương ứng |
|---|---|---|---|---|---|---|---|
| PT-18 | YC-31, YC-32 | Số sao được chọn | 1 sao đến 5 sao | 0 sao, hơn 5 sao | 1 và 5 | 1, 5 | TC-54, TC-55, TC-56 |
| PT-19 | YC-33, YC-34 | Chuỗi URL | Chuỗi HTTPS hợp lệ | Chuỗi rỗng, HTTP, sai định dạng | Chuỗi rỗng và ví dụ HTTP/HTTPS | `""`, `http://example.com`, `https://example.com` | TC-57, TC-58, TC-59 |
| PT-20 | YC-35, YC-36 | Quyền và dịch vụ vị trí | Từ chối, Allow only this time, GMS khả dụng | GMS không khả dụng, quyền bị khóa | Trạng thái quyền ban đầu và sau Start/Stop | deny; allow one time; stop/start | TC-60, TC-61, TC-62, TC-71 |

---

## 4. CA KIỂM THỬ (TEST CASE)

| Mã TC | KB | YC | PT | Tiêu đề | Tiền điều kiện | Dữ liệu đầu vào | Các bước thực hiện | Kết quả mong đợi | Hậu điều kiện |
|---|---|---|---|---|---|---|---|---|---|
| TC-54 | KB-18 | YC-31 | PT-18 | Chọn một sao | Từ Catalog, mở Backpack, giỏ trống | 1 sao | Mở Backpack → chạm sao thứ nhất → đối chiếu hộp thoại | Hộp thoại hiển thị “Thank you for submitting your review!” | Đóng hộp thoại, về Catalog |
| TC-55 | KB-18 | YC-31 | PT-18 | Chọn năm sao | Từ Catalog, mở Backpack, giỏ trống | 5 sao | Mở Backpack → chạm sao thứ năm → đối chiếu hộp thoại | Hiển thị thông báo cảm ơn | Đóng hộp thoại, về Catalog |
| TC-56 | KB-18 | YC-32 | PT-18 | Đóng phản hồi | Hộp thoại đánh giá đang mở | Chọn 1 sao, mở hộp thoại | Chọn sao → chạm Close/Continue → đối chiếu màn chi tiết | Quay về màn hình chi tiết, không còn hộp thoại | Khôi phục Catalog |
| TC-57 | KB-19 | YC-33 | PT-19 | URL rỗng | Mở WebView | Chuỗi rỗng | Để trống URL → chạm Go To Site → đọc thông báo | Hiển thị “Please provide a correct HTTPS url.” | Xóa URL, quay menu |
| TC-58 | KB-19 | YC-33 | PT-19 | URL HTTP | Mở WebView | `http://example.com` | Nhập HTTP → chạm Go To Site → đối chiếu | Phải từ chối vì không phải HTTPS; phân biệt lỗi xác thực và lỗi mạng | Xóa URL, quay menu |
| TC-59 | KB-19 | YC-34 | PT-19 | URL HTTPS | Mở WebView, có mạng | `https://example.com` | Nhập HTTPS → chạm Go To Site → đối chiếu nội dung | Trang example.com tải và nội dung tài liệu hiển thị | Đóng WebView, quay menu |
| TC-60 | KB-20 | YC-35 | PT-20 | Từ chối quyền vị trí | Quyền chưa cấp | Từ chối quyền | Chạm Start Observing → chọn từ chối → đọc trạng thái | Quyền bị từ chối; ứng dụng không cấp quyền ngầm | Khôi phục quyền, đóng màn hình |
| TC-61 | KB-20 | YC-35 | PT-20 | Cấp một lần trên Google APIs | AVD Android 14 Google APIs, GMS hoạt động | Tọa độ giả lập | Cài quyền chưa cấp → chạm Start → chọn Allow only this time → ghi tọa độ | Quyền được cấp một lần, tọa độ được cập nhật | Thu hồi quyền và dừng quan sát |
| TC-62 | KB-20 | YC-36 | PT-20 | Dừng rồi bật lại theo dõi | AVD Android 14 Google APIs, GMS hoạt động | Tọa độ trước/sau | Chạm Stop → ghi trạng thái → chạm Start → ghi tọa độ mới | Dừng khi Stop; bắt đầu lại sau Start | Thu hồi quyền |
| TC-71 | KB-20 | YC-35 | PT-20 | Cấp quyền vị trí | Quyền đã được cấp hoặc bị khóa theo trạng thái Android | Fine và Coarse location permission | Mở Geo Location → kiểm tra quyền → chạm Start → ghi tọa độ | Quyền được cấp hoặc trạng thái bị khóa được ghi rõ; tọa độ cập nhật khi có quyền | Thu hồi quyền và dừng quan sát |

---

## 5. DỮ LIỆU KIỂM THỬ

| Mã DL | Tên bộ dữ liệu | Ca sử dụng | Màn hình | Nội dung | Cách tạo | Dọn dữ liệu | Riêng tư |
|---|---|---|---|---|---|---|---|
| DL-20 | Dữ liệu đánh giá | TC-54, TC-55, TC-56 | Chi tiết Backpack | Chi tiết Backpack; 1 sao và 5 sao | Sao bằng state local | Quay lại Catalog | Không |
| DL-21 | Dữ liệu URL | TC-57, TC-58, TC-59 | WebView | Chuỗi rỗng, HTTP và HTTPS | Nhập bằng Appium | Clear URL, quay menu | Không |
| DL-22 | Dữ liệu định vị | TC-60, TC-61, TC-62, TC-71 | Geo Location | Tọa độ giả lập Google APIs | Cấu hình ADB `emu geo fix` | Thu hồi quyền và Stop Observing | Không |

---

## 6. THỦ TỤC KIỂM THỬ (TEST PROCEDURE)

| Bước | Nhóm ca | Mã TC | Tiền điều kiện | Dữ liệu | Thời lượng ước tính | Cách chạy | Dọn sau bước |
|---:|---|---|---|---|---:|---|---|
| 20 | Đánh giá | TC-54, TC-55, TC-56 | App đã khởi động, mở Catalog | DL-20 | 8 phút | Tay/Appium | Đóng dialog, về Catalog |
| 21 | WebView | TC-57, TC-58, TC-59 | App đã khởi động, có mạng khi chạy HTTPS | DL-21 | 8 phút | Tay/Appium | Clear URL, quay menu |
| 22 | Vị trí | TC-60, TC-61, TC-62, TC-71 | TC-60 dùng default; TC-61/62 cần Google APIs với GMS | DL-22 | 12 phút | Tay/Appium | Dừng quan sát, thu hồi quyền |

**Lệnh chạy tự động:**

```bash
python -m pytest kichban_tu_dong/test_extras.py -v
```

**Biến môi trường:**

```bash
ANDROID_SERIAL=<serial-thiet-bi>
APPIUM_URL=http://127.0.0.1:4731
EVIDENCE_DIR=BangChung/A49047/<run-folder>
```

---

## 7. SỔ GHI KẾT QUẢ CHẠY KIỂM THỬ (TEST LOG)

| Lượt | Ngày giờ | Mã TC | Phiên bản | Môi trường | Kết quả thực tế | Trạng thái | Mã lỗi | Bằng chứng |
|---|---|---|---|---|---|---|---|---|
| L1 | 16/12/2026 22:28:13 | TC-54 | 2.3.0 (27) | Android 15/API 35; CPH2531; Appium 3.8.0 | Chọn 1 sao; hộp thoại cảm ơn hiển thị đúng | Đạt | — | [TC-54-L1.png](../BangChung/A49047/run-2026-12-16-05/TC-54-L1.png) |
| L1 | 16/12/2026 22:28:20 | TC-55 | 2.3.0 (27) | Android 15/API 35; CPH2531; Appium 3.8.0 | Chọn 5 sao; hộp thoại cảm ơn hiển thị đúng | Đạt | — | [TC-55-L1.png](../BangChung/A49047/run-2026-12-16-05/TC-55-L1.png) |
| L1 | 16/12/2026 22:28:28 | TC-56 | 2.3.0 (27) | Android 15/API 35; CPH2531; Appium 3.8.0 | Đóng hộp thoại; vùng đánh giá còn hiển thị | Đạt | — | [TC-56-L1.png](../BangChung/A49047/run-2026-12-16-05/TC-56-L1.png) |
| L1 | 16/12/2026 22:28:37 | TC-57 | 2.3.0 (27) | Android 15/API 35; CPH2531; Appium 3.8.0 | URL rỗng bị từ chối với thông báo HTTPS | Đạt | — | [TC-57-L1.png](../BangChung/A49047/run-2026-12-16-05/TC-57-L1.png) |
| L1 | 16/12/2026 22:28:46 | TC-58 | 2.3.0 (27) | Android 15/API 35; CPH2531; Appium 3.8.0 | WebView báo `net::ERR_NAME_NOT_RESOLVED` | Bị chặn | — | [TC-58-L1.png](../BangChung/A49047/run-2026-12-16-05/TC-58-L1.png) |
| L1 | 16/12/2026 22:28:59 | TC-59 | 2.3.0 (27) | Android 15/API 35; CPH2531; Appium 3.8.0 | Nội dung example.com tải trong WebView | Đạt | — | [TC-59-L1.png](../BangChung/A49047/run-2026-12-16-05/TC-59-L1.png) |
| L1 | 16/12/2026 22:29:06 | TC-60 | 2.3.0 (27) | Android 15/API 35; CPH2531; Appium 3.8.0 | Quyền Fine/Coarse đã được cấp trước; không hiện hộp thoại | Bị chặn | — | [TC-60-L1.png](../BangChung/A49047/run-2026-12-16-05/TC-60-L1.png) |
| L1 | 16/12/2026 22:29:14 | TC-61 | 2.3.0 (27) | Android 15/API 35; CPH2531; GMS có sẵn; Appium 3.8.0 | Cần AVD Android 14 Google APIs; thiết bị hiện tại là điện thoại vật lý | Bị chặn | — | [TC-61-L1.png](../BangChung/A49047/run-2026-12-16-05/TC-61-L1.png) |
| L1 | 16/12/2026 22:29:21 | TC-62 | 2.3.0 (27) | Android 15/API 35; CPH2531; GMS có sẵn; Appium 3.8.0 | Cần AVD Android 14 Google APIs; thiết bị hiện tại là điện thoại vật lý | Bị chặn | — | [TC-62-L1.png](../BangChung/A49047/run-2026-12-16-05/TC-62-L1.png) |
| L1 | 17/12/2026 01:32:34 | TC-71 | 2.3.0 (27) | Android 15/API 35; CPH2531; quyền đã được cấp; Appium 3.8.0 | latitude `20.9069337`; longitude `105.6447159` | Đạt | — | [TC-71-L1-02.png](../BangChung/A49047/TC-71-L1-02.png) |

**Tổng lượt trong bảng trên:** 10 ca/đợt ghi nhận; 6 Đạt, 4 Bị chặn.

**Tổng thời gian chạy ghi trong workbook:** 1,40 phút theo các dòng chạy L1 hiện có.

---

## 8. BÁO CÁO LỖI (BUG REPORT)

Sheet 11 của workbook A49047 hiện chưa có dòng lỗi được xác nhận. Không tạo mã lỗi từ kết quả bị chặn hoặc từ quan sát chưa có căn cứ.

| Mã | Mã TC | Trạng thái | Ghi chú |
|---|---|---|---|
| BUG-01 | TC-26/YC-36 | Chờ xác nhận | Dành cho sự cố vị trí thiếu GMS. Tái hiện cho thấy `SERVICE_INVALID`; chưa xác nhận là lỗi ứng dụng. |

Các trường BUG-01 trong workbook tổng hợp nên ghi:

- Điều kiện: Thiết bị/AVD thiếu Google Play Services.
- Bước tái hiện: Mở Geo Location → chạm Start Observing.
- Quan sát: Vị trí trống hoặc ứng dụng dừng.
- Kỳ vọng/căn cứ: YC-36 yêu cầu ứng dụng không dừng và có thông báo/trạng thái lỗi rõ ràng; YC-36 đang ở mức phỏng đoán.
- Bằng chứng: [TC-26-L1.png](../anh/TC-26-L1.png), [BUG-01.png](../anh/BUG-01.png).

---

## 9. RỦI RO KIỂM THỬ VÀ ĐÁNH GIÁ HIỆU QUẢ

### Rủi ro kiểm thử

| Mã | Rủi ro | Loại | Phòng ngừa | Xử lý |
|---|---|---|---|---|
| RT-01 | Quyền vị trí đã được cấp trước | Môi trường | Kiểm tra `dumpsys package` | Thu hồi quyền nếu có thể và ghi lại |
| RT-02 | Thiếu Google Play Services/GMS | Môi trường | Chạy trên AVD Google APIs | Dừng TC-61/TC-62 và ghi bị chặn |
| RT-03 | DNS làm sai khác HTTP/HTTPS | Mạng | Kiểm tra kết nối và tách loại lỗi | Ghi riêng DNS, không kết luận lỗi xác thực |
| RT-04 | Quyền bị khóa `USER_FIXED` | Môi trường | Ghi trạng thái quyền trước chạy | Không ép cấp quyền; ghi TC-71 bị chặn |
| RT-05 | Kết luận sai yêu cầu đánh giá | Căn cứ yêu cầu | Đối chiếu nguồn APK/quan sát | Hỏi chủ hệ thống trước khi kết luận |

### Chỉ số tự động có thể xác định

| Chỉ số | Giá trị |
|---|---:|
| Kịch bản kiểm thử | 3 |
| Ca thiết kế | 10 |
| Ca đã ghi trong lượt L1 gần nhất | 10 |
| Ca Đạt | 6 |
| Ca Bị chặn | 4 |
| Tỷ lệ đạt trên 10 ca đã ghi | 60% |
| Tỷ lệ đạt trong các ca không bị chặn | 100% |
| Ca đã tự động hoá | 10 |
| Tỷ lệ tự động hoá | 100% |
| Lỗi đã xác nhận trong sheet 11 | 0 |
| Lỗi trong trạng thái mở | Chưa xác nhận |
| Độ phủ nhánh hộp trắng | Chưa đo |

---

## 10. KỊCH BẢN KIỂM THỬ TỰ ĐỘNG

| Mã | Tên kịch bản | Ca phủ | Công cụ | Tệp | Lệnh chạy | Tiền điều kiện | Dữ liệu | Kiểm tra |
|---|---|---|---|---|---|---|---|---|
| KBA-13 | Extras — đánh giá, WebView, vị trí | TC-54–TC-71 | Python 3.12; pytest 8.4.2; Appium-Python-Client 6.0.8; UiAutomator2 8.7.0 | [test_extras.py](../kichban_tu_dong/test_extras.py) | `python -m pytest kichban_tu_dong/test_extras.py -v` | `ANDROID_SERIAL`, Appium, EVIDENCE_DIR; TC-61/62 cần AVD Android 14 Google APIs | `example.com`; tọa độ giả lập | Arrange–Act–Assert; resource-id; screenshot; JSON |

**Lượt chạy gần nhất:** 2 lượt ghi trong danh mục, 6 ca đạt, 4 ca bị chặn/skip.

**Thời gian chạy ghi trong workbook:** 78,32 giây.

**Đánh giá ban đầu:** Phù hợp để kiểm tra UI, quyền Android và tạo bằng chứng. Có thể bị chặn do thiết bị, GMS, DNS hoặc trạng thái quyền; cần tách kết quả môi trường khỏi kết quả chức năng.

---

## 11. MA TRẬN TRUY VẾT

| Mã YC | Cụm chức năng | KB | PT | TC | Đã chạy | Kết quả lượt cuối | Lỗi | Tự động hoá |
|---|---|---|---|---|---|---|---|---|
| YC-31 | Đánh giá | KB-18 | PT-18 | TC-54, TC-55 | Có | Đạt | — | Có |
| YC-32 | Đánh giá | KB-18 | PT-18 | TC-56 | Có | Đạt | — | Có |
| YC-33 | WebView | KB-19 | PT-19 | TC-57, TC-58 | Có | TC-57 đạt; TC-58 bị chặn do DNS | — | Có |
| YC-34 | WebView | KB-19 | PT-19 | TC-59 | Có | Đạt | — | Có |
| YC-35 | Vị trí | KB-20 | PT-20 | TC-60, TC-61, TC-71 | Có | TC-60 và TC-61 bị chặn; TC-71 đạt | — | Có |
| YC-36 | Vị trí | KB-20 | PT-20 | TC-62 | Có | Bị chặn do cần AVD Android 14 Google APIs | BUG-01 ghi trùng; chờ xác nhận | Có |

---

## 12. BÁO CÁO TỔNG KẾT KIỂM THỬ

### 1. Hệ thống và phiên bản đã kiểm thử

- Sauce Labs My Demo App Android.
- Phiên bản APK 2.3.0 build 27.
- SHA-256 APK: `bd3a3d6f2d50e076b2701ed2cc6a0ca82157b40a7033cf5be9f5d084b6591ec8`.

### 2. Thời gian kiểm thử

- Từ 16/12/2026 đến 17/12/2026.

### 3. Tổng số giờ công cả nhóm

- Chưa có tổng giờ công cá nhân/tập thể đầy đủ trong sheet 15 và sheet 09 của workbook.
- Thời lượng thủ tục ước tính cho ba bước A49047 là 28 phút.
- Tổng thời gian chạy ghi trong các dòng test log L1 hiện tại là 1,40 phút.

### 4. Phạm vi đã kiểm thử

- Đánh giá bằng 1 sao và 5 sao.
- Đóng hộp thoại phản hồi.
- URL rỗng, HTTP và HTTPS.
- Quyền vị trí Fine/Coarse.
- Cấp quyền, trạng thái quyền đã cấp và Start/Stop Observing.
- TC-71 đã xác minh cập nhật latitude/longitude khi quyền đã được cấp.

### 5. Phạm vi chưa kiểm thử và lý do

- TC-60 chưa chạy thành công cho kịch bản “chưa cấp quyền” vì quyền đã được cấp trước.
- TC-61/TC-62 chưa chạy trên môi trường đúng vì cần AVD Android 14 Google APIs.
- TC-58 chưa phân biệt được rõ hành vi HTTP/DNS do mạng trả về `ERR_NAME_NOT_RESOLVED`.
- Lần chạy không xác minh thêm các thương hiệu điện thoại, phiên bản Android ngoài 15/API 35 hoặc GMS chưa cài.

### 6. Tiêu chuẩn hoàn thành đặt ra ở kế hoạch

- Thiết kế đủ tiền điều kiện, bước, dữ liệu và kết quả mong đợi.
- Chạy ca ưu tiên Cao.
- Ghi kết quả và bằng chứng.
- Tách ca bị chặn khỏi ca không đạt.
- Chạy lại sau khi sửa lỗi.

### 7. Đã đạt tiêu chuẩn hoàn thành chưa

- **Đạt một phần.**
- Đã đủ 10 ca thiết kế cho phần A49047 và đã có lượt ghi cho toàn bộ 10 ca.
- Có 6 ca đạt; 4 ca bị chặn do môi trường hoặc trạng thái quyền.
- Chưa đủ điều kiện để kết luận toàn bộ YC-35/YC-36 đạt.

### 8. Kết luận về chất lượng hệ thống

- Trong phạm vi đã kiểm thử, đánh giá sao, đóng hộp thoại, URL rỗng và trang HTTPS hoạt động trong các ca không bị chặn.
- Không nên phát hành kết luận “không có lỗi” cho cụm vị trí: TC-61/TC-62 chưa chạy trên môi trường bắt buộc và TC-60 chưa kiểm tra trạng thái từ chối khi quyền chưa cấp.
- Ghi nhận TC-71 đạt sau khi quyền đã được cấp và app cập nhật tọa độ.

### 9. Ba lỗi đáng chú ý nhất và lý do chọn

Workbook chưa xác nhận lỗi nào ở sheet 11 nên không thể liệt kê ba lỗi đã xác nhận. Ba vấn đề đáng theo dõi là:

1. **Ứng dụng/dịch vụ vị trí không khả dụng trên thiết bị thiếu GMS** — ảnh hưởng trực tiếp tới YC-36 và chưa xác nhận là lỗi app hay giới hạn môi trường.
2. **TC-58 bị DNS thay vì phản hồi xác thực URL HTTP** — chưa phân biệt hành vi ứng dụng và lỗi mạng.
3. **Quyền vị trí đã được cấp trước hoặc bị khóa `USER_FIXED`** — làm không thể chạy kịch bản từ chối/cấp quyền theo đúng điều kiện.

### 10. Lỗi còn đang mở và rủi ro phát hành

- BUG-01/YC-36 đang chờ xác nhận.
- Rủi ro phát hành: không đánh giá được ứng dụng trên máy thiếu GMS hoặc trạng thái quyền tĩnh.
- TC-58 và TC-60/TC-61/TC-62 là rủi ro môi trường, không được tính là lỗi ứng dụng đã xác nhận.

### 11. Vùng nghi còn nhiều lỗi chưa tìm ra

- Dịch vụ vị trí sau thay đổi quyền trong lúc app đang chạy.
- Dừng và khởi động lại quan sát.
- Xử lý GMS không khả dụng.
- URL có scheme sai, domain sai hoặc chứng chỉ HTTPS không hợp lệ.
- Hành vi đánh giá sau khi đóng, reset app state hoặc đăng xuất.

### 12. Điều làm khác khi kiểm thử lại

- Chuẩn bị trạng thái quyền trong ADB trước mỗi ca.
- Chạy TC-60 và TC-71 ở thiết bị sạch.
- Dành một AVD Android 14 Google APIs riêng cho TC-61/TC-62.
- Kiểm tra DNS trước TC-58.
- Ghi một dòng kết quả mới cho mỗi lượt chạy lại thay vì ghi đè lượt cũ.
- Xác nhận YC-31/YC-32/YC-36 với chủ hệ thống trước khi kết luận lỗi.

### 13. Đánh giá công cụ tự động

**Đáng dùng:**

- Tái hiện thao tác đánh giá, WebView và vị trí.
- Tạo screenshot/JSON theo từng TC.
- Tách ca chặn qua pytest skip/block.

**Không đáng/giới hạn:**

- Phụ thuộc Appium, ADB và trạng thái thiết bị.
- Không xử lý chắc chắn DNS hoặc GMS.
- Không thay thế việc kiểm tra quyền Android thủ công.
- TC-61/TC-62 yêu cầu môi trường riêng nên kịch bản không ổn định trên mọi thiết bị.
