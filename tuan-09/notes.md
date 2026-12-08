# Ghi chú tuần 9 – Màn giỏ hàng (YOUR CART) & Ổn định bộ kiểm thử (Nhóm A1)

## 1. Mục tiêu và công việc đã làm

- Hoàn thiện **Chức năng 4 của Nhóm A1: Màn giỏ hàng (`YOUR CART`)** trong `tuan-09/test_cart.py` và `tuan-09/testcases.md`, áp dụng đúng 3 mục tài liệu `selenium-python` (`5.1 Explicit Waits`, `7.20 WebElement`, `4.3 By XPath`) và đầy đủ các hàm: `AppiumBy.ACCESSIBILITY_ID`, `AppiumBy.XPATH`, `find_elements`, `text`, `click`, `WebDriverWait`, `EC.visibility_of_element_located`.
- Rà soát và gia cố độ ổn định cho cả các tuần trước (`tuan-04` → `tuan-08`): bổ sung `options.udid = DEVICE_NAME` để khóa chặt đúng thiết bị `emulator-5554`.
- Chạy kiểm thử ổn định **3 lần liên tiếp** đạt **3/3 PASSED ở cả 3 lần** (`tuan-09/run_log.md`) và chuẩn bị kịch bản video demo 3 phút (`tuan-09/video.md`).

## 2. Trả lời câu hỏi phần đọc

### Câu 1: Bài kiểm thử nào của team đang chờ chưa đúng điều kiện, nên đổi sang điều kiện nào?
- Trước khi sửa ở tuần 9, hàm `dang_nhap_vao_products()` kiểm tra ngay bằng `find_elements` mà không chờ app vẽ xong màn hình đầu tiên, và bước `dang_xuat()` bấm `RESET APP STATE` rồi bấm ngay `LOGOUT` khi menu đang đóng.
- Nhóm đã đổi sang dùng `options.force_app_launch = True` kết hợp chờ `EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))` và `WebDriverWait` chờ số lượng `test-Item` + badge giỏ hàng thay đổi đúng giá trị mong muốn.

### Câu 2 (Tùy chọn – Page Object Models): Tách code theo từng trang có giúp bài kiểm thử dễ sửa hơn khi giao diện thay đổi không?
- Rất nhiều: hiện tại từ tuần 5 đến tuần 9, các hàm `tao_driver()`, `dang_nhap_vao_products()`, `lay_so_badge_gio_hang()` đang bị lặp lại ở nhiều file. Nếu Swag Labs đổi accessibility id `test-Username` hay `test-Cart`, phải sửa ở 5 file khác nhau.
- Khi tách sang **Page Object Model** (Tuần 11) với `locators.py`, `BasePage`, `LoginPage`, `ProductsPage`, `CartPage`…, giao diện thay đổi chỉ cần sửa **1 chỗ duy nhất**.

## 3. Các lỗi đã gặp và cách sửa trong tuần 9

1. **Lỗi chọn nhầm thiết bị ADB (`127.0.0.1:16384 offline`):** Bổ sung `options.udid = DEVICE_NAME` vào mọi `UiAutomator2Options` từ `tuan-04` → `tuan-09`.
2. **Lỗi race condition khi reset giỏ qua menu trượt:** Thay chuỗi bấm `RESET APP STATE` + `LOGOUT` bằng `options.force_app_launch = True` + `terminate_app`/`activate_app`.
3. **Lỗi nút `CONTINUE SHOPPING` bị khuất khi giỏ có nhiều món:** Tự động cuộn `mobile: scrollGesture` nếu chưa thấy nút trong viewport trước khi bấm.
4. **Lỗi emulator dùng GPU host tự thoát sau phiên dài:** Chuyển sang `-gpu swiftshader_indirect` và `-no-window`, chạy ổn định 3/3 lần liên tiếp.

## 4. Ghi chú theo từng thành viên

- **A48546 (Trưởng nhóm – ktphu1612):** Khảo sát cấu trúc cây `test-Item` trong `YOUR CART`, viết `tuan-09/test_cart.py`, phân tích và xử lý 3 lỗi chập chờn thực tế (thiếu `udid`, race condition menu, GPU emulator) để đạt 3/3 lần chạy liên tiếp.
- **A48942:** Viết `tuan-09/testcases.md` và đối chiếu XPath tương đối (`.//android.view.ViewGroup[@content-desc="test-Description"]/android.widget.TextView[1]`) theo mục `4.3 By XPath`.
- **A48268 (Đinh Văn Thanh):** Lập nhật ký `tuan-09/run_log.md` tổng hợp 3 lần chạy và chuẩn bị kịch bản quay video dự phòng 3 phút trong `tuan-09/video.md`.
- **A49047 (Lê Văn Việt):** Rà soát và đồng bộ `options.udid = DEVICE_NAME` sang các bài kiểm thử tuần 4–8, kiểm tra trường hợp biên mở `YOUR CART` khi giỏ trống (`TC-CART-03`).

## 5. Ghi chú về việc dùng AI

- Nhóm dùng AI hỗ trợ phân tích log stacktrace `adb.exe: device offline` và cơ chế `force_app_launch` của UiAutomator2.
- Tất cả các lần chạy lỗi, nguyên nhân gốc và kết quả 3 lần chạy liên tiếp đạt 100% (`102.77s`, `105.61s`, `96.74s`) đều là số liệu chạy thực tế trên emulator `Pixel_7`.
