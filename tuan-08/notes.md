# Ghi chú tuần 8 – API nâng cao, Màn DRAWING & Báo cáo HTML (Nhóm A1)

## 1. Mục tiêu và công việc đã làm

- Hoàn thiện **Chức năng 3 của Nhóm A1: Màn DRAWING & hộp thoại quyền** (`tuan-08/test_drawing.py`, `tuan-08/testcases.md`), áp dụng đầy đủ 3 mục tài liệu `selenium-python` (`7.2 Action Chains`, `3.5 Popup dialogs`, `7.20 WebElement`) và 8 hàm bắt buộc:
  - `ActionBuilder`, `PointerInput (touch)`, `pointer_down`, `move_to`, `pointer_up`
  - `execute_script("mobile: dragGesture", ...)`
  - `switch_to.alert`
  - `element.screenshot(...)`
- Cài/dùng `pytest-html` chạy **toàn bộ 15 bài kiểm thử (Tuần 4 → Tuần 8)** bằng một câu lệnh và xuất báo cáo HTML độc lập `tuan-08/report.html`.

## 2. Trả lời câu hỏi phần đọc

### Câu 1: Vì sao nên tạo báo cáo dạng một file duy nhất (`--self-contained-html`) khi gửi cho người khác?
- Mặc định `pytest-html` tách CSS/JS ra thư mục `assets/` riêng; nếu chỉ gửi file `report.html` thì người nhận mở ra sẽ mất toàn bộ định dạng, bảng và bộ lọc.
- Thêm cờ `--self-contained-html` giúp nhúng toàn bộ CSS/JS vào duy nhất file `tuan-08/report.html`, dễ nộp lên GitHub, đính kèm email hoặc mở xem trực tiếp trên mọi trình duyệt.

### Câu 2 (Tùy chọn – pytest Fixtures): Có thể gom phần mở và đóng Appium vào một chỗ dùng chung không?
- Có: dùng `@pytest.fixture` với `yield driver` trong `conftest.py` giúp gom toàn bộ logic `tao_driver()`, đăng nhập sẵn, và `dang_xuat()` + `dong_app()` vào một chỗ duy nhất. Nhóm sẽ áp dụng triệt để fixture khi tổ chức lại toàn bộ code theo Page Object ở Tuần 11.

## 3. Điểm kỹ thuật đáng chú ý từ thực tế chạy

- **Xác định vùng vẽ trong WebView:** Khung vẽ của Swag Labs nằm bên trong `android.webkit.WebView` (`Signature Pad demo`). Dùng `AppiumBy.ID` với `"signature-pad"` bị UiAutomator2 tự ghép prefix `com.swaglabsmobileapp:id/` nên không khớp; đổi sang `AppiumBy.CLASS_NAME, "android.webkit.WebView"` giúp định vị ổn định 100%.
- **Kiểm chứng nét vẽ bằng `element.screenshot`:** Do nét vẽ là pixel trên `<canvas>` HTML chứ không phải phần tử DOM/Android View rời rạc, nhóm chụp ảnh riêng phần tử `canvas.screenshot(...)` trước vẽ, sau vẽ và sau bấm `CLEAR` rồi so sánh trực tiếp dữ liệu nhị phân PNG (kèm `WebDriverWait` thay cho `time.sleep`).
- **Xử lý hai lớp hộp thoại với `switch_to.alert`:** Lần đầu bấm `SAVE`, Android bật hộp thoại xin quyền bộ nhớ (`Allow Swag Labs Mobile App to access photos...`), sau khi `accept()` app mới hiện hộp thoại `"Save drawing\nDrawing saved successfully to gallery"`. Khi khung vẽ trống, bấm `SAVE` không hiện hộp thoại (`NoAlertPresentException`).

## 4. Kết quả chạy & rà soát độ ổn định bộ test (chuẩn bị tuần 9)

- Chạy riêng `pytest tuan-08/test_drawing.py -v`: **3/3 PASSED (65.92s)**.
- Chạy toàn bộ bộ kiểm thử bằng 1 câu lệnh:
  ```powershell
  pytest tuan-04 tuan-05 tuan-06 tuan-07 tuan-08 --html=tuan-08/report.html --self-contained-html -v
  ```
  - **Kết quả:** **15/15 PASSED trong 256.45 giây (0:04:16)** — file báo cáo: `tuan-08/report.html`.
- **Danh sách bài còn lỗi / cần lưu ý cho tuần 9:**
  - Không có bài nào bị fail (15/15 PASSED).
  - *Điểm cần tối ưu ở tuần 9–11:* Hiện mỗi hàm test tự khởi tạo và đóng 1 session Appium nên 15 bài mất ~4 phút 16 giây; ngoài ra cần chú ý trạng thái quyền bộ nhớ ở `TC-DRAW-02` (đã xử lý linh hoạt cả hai trường hợp đã cấp quyền và chưa cấp quyền).

## 5. Ghi chú theo từng thành viên

- **A48546 (Trưởng nhóm – ktphu1612):** Khảo sát cây UI màn `DRAWING`, cài đặt cử chỉ vẽ `ActionBuilder` + `PointerInput (touch)` và `mobile: dragGesture`, chạy xuất báo cáo `tuan-08/report.html` 15/15 PASSED.
- **A48942:** Viết đặc tả `tuan-08/testcases.md`, tìm hiểu tài liệu `pytest-html` (`--self-contained-html`) và kiểm tra hiển thị báo cáo HTML trên trình duyệt.
- **A48268 (Đinh Văn Thanh):** Kiểm tra hành vi `switch_to.alert` trên cả 2 trường hợp (có quyền / chưa có quyền bộ nhớ) và ca ngoại lệ bấm `SAVE` khi khung vẽ trống.
- **A49047 (Lê Văn Việt):** Kiểm tra hàm `element.screenshot(...)` trên `WebView` và rà soát độ ổn định khi chạy nối tiếp 15 test case trên 1 lệnh `pytest`.

## 6. Ghi chú về việc dùng AI

- Nhóm tra cứu với AI cách dựng W3C Touch Actions trong Selenium 4 (`ActionBuilder` + `PointerInput(interaction.POINTER_TOUCH, "touch")` + `move_to`/`pointer_down`/`pointer_up`) vì các ví dụ cũ dùng `TouchAction` đã bị loại bỏ khỏi Appium-Python-Client mới.
- Nhóm tự chạy thực tế trên emulator để kiểm chứng 2 hộp thoại liên tiếp sau khi bấm `SAVE` và phát hiện đặc thù `AppiumBy.ID` trên WebView.
