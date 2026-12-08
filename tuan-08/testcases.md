# Test cases – Tuần 8 – Chức năng Màn DRAWING & hộp thoại quyền (Nhóm A1)

## 1. Thông tin chung

| Mục | Nội dung |
|---|---|
| Ứng dụng | Swag Labs (Android) |
| Màn hình kiểm thử | `Menu → DRAWING` (`test-DRAWING-SCREEN`) |
| Công cụ | Appium 2 + UiAutomator2, Python + pytest + `pytest-html` |
| Tài liệu `selenium-python` áp dụng | `7.2 Action Chains`, `3.5 Popup dialogs`, `7.20 WebElement` |
| API / hàm chính sử dụng | `ActionBuilder`, `PointerInput (touch)`, `pointer_down`, `move_to`, `pointer_up`, `execute_script (mobile: dragGesture)`, `switch_to.alert`, `screenshot (element)` |
| Thiết bị | Android emulator `Pixel_7` (`emulator-5554`) |
| Phạm vi | 3 test case cho màn `DRAWING` + xuất báo cáo HTML tổng hợp (`tuan-08/report.html`) cho toàn bộ bộ test T4–T8 |

## 2. Điều kiện chung & Locator kiểm chứng trên app thật

- Nút mở menu: `AppiumBy.ACCESSIBILITY_ID` → `test-Menu`
- Mục `DRAWING` trong menu: `AppiumBy.ACCESSIBILITY_ID` → `test-DRAWING`
- Khung màn vẽ: `AppiumBy.ACCESSIBILITY_ID` → `test-DRAWING-SCREEN`
- Vùng canvas vẽ (`Signature Pad demo`): `AppiumBy.CLASS_NAME` → `android.webkit.WebView`
- Nút xóa nét vẽ: `AppiumBy.ACCESSIBILITY_ID` → `test-CLEAR`
- Nút lưu ảnh: `AppiumBy.ACCESSIBILITY_ID` → `test-SAVE`
- Hộp thoại hệ thống / ứng dụng sau khi bấm `SAVE`: xử lý qua `driver.switch_to.alert` (`Allow Swag Labs Mobile App...` khi cần cấp quyền và `Save drawing\nDrawing saved successfully to gallery`).

## 3. Danh sách test case

| ID | Tên test case | Loại | Mục tài liệu minh họa | Kết quả mong đợi tóm tắt |
|---|---|---|---|---|
| TC-DRAW-01 | Vẽ nét bằng `ActionBuilder` + `PointerInput (touch)`, đối chiếu ảnh phần tử và bấm `CLEAR` | Hợp lệ | `7.2`, `7.20` | Ảnh canvas sau vẽ khác ảnh trống; sau bấm `CLEAR` ảnh canvas trở về trống |
| TC-DRAW-02 | Vẽ nét bằng `mobile: dragGesture`, bấm `SAVE` và xử lý hộp thoại qua `switch_to.alert` | Hợp lệ | `7.2`, `3.5`, `7.20` | Hiện hộp thoại lưu thành công (`Drawing saved successfully to gallery`), chấp nhận được bằng `alert.accept()` |
| TC-DRAW-03 | Bấm `SAVE` khi khung vẽ trống không hiển thị hộp thoại (`NoAlertPresentException`) | Ngoại lệ / Sai | `3.5`, `7.20` | Không xuất hiện alert (`TimeoutException` khi chờ `EC.alert_is_present()`, `switch_to.alert` ném `NoAlertPresentException`) |

## 4. Chi tiết từng test case

### TC-DRAW-01 – Vẽ nét bằng `ActionBuilder` + `PointerInput` và xóa bằng `CLEAR`

- **Các bước:**
  1. Đăng nhập và mở `Menu → DRAWING`, chờ vùng `WebView` hiển thị.
  2. Chụp ảnh riêng phần tử vùng vẽ bằng `canvas.screenshot(...)` (trạng thái trống).
  3. Dùng `ActionBuilder` kết hợp `PointerInput(interaction.POINTER_TOUCH, "touch")` thực hiện `move_to` → `pointer_down` → `move_to` → `pointer_up` → `perform()`.
  4. Chụp lại ảnh phần tử `canvas.screenshot(...)` và so sánh dữ liệu nhị phân với ảnh trống.
  5. Bấm `test-CLEAR`, chờ ảnh canvas thay đổi lại và xác nhận khác ảnh có nét vẽ.
- **Kết quả mong đợi:** Ảnh canvas sau vẽ khác ảnh trống; sau khi bấm `CLEAR` nét vẽ bị xóa sạch.
- **Hàm tự động:** `test_ve_net_bang_action_builder_va_xoa_bang_clear`

---

### TC-DRAW-02 – Vẽ bằng `mobile: dragGesture`, bấm `SAVE` và xử lý hộp thoại bằng `switch_to.alert`

- **Các bước:**
  1. Mở `Menu → DRAWING`, lấy khung hình `canvas.rect`.
  2. Gọi `driver.execute_script("mobile: dragGesture", ...)` kéo một nét chéo bên trong vùng vẽ.
  3. Bấm nút `test-SAVE`.
  4. Chờ `EC.alert_is_present()`, đọc `driver.switch_to.alert.text`: nếu là hộp thoại xin quyền lưu trữ Android thì bấm `accept()` rồi chờ tiếp hộp thoại kết quả.
  5. Kiểm tra nội dung hộp thoại chứa `"Drawing saved successfully"` rồi bấm `alert.accept()`.
- **Kết quả mong đợi:** Xử lý trơn tru cả hộp thoại quyền (nếu xuất hiện) lẫn hộp thoại thông báo lưu ảnh thành công.
- **Hàm tự động:** `test_ve_bang_drag_gesture_va_luu_xu_ly_hop_thoai_alert`

---

### TC-DRAW-03 – Bấm `SAVE` trên khung vẽ trống không hiện hộp thoại

- **Các bước:**
  1. Mở `Menu → DRAWING`, bấm `test-CLEAR` để đảm bảo không có nét vẽ nào.
  2. Bấm `test-SAVE`.
  3. Kiểm tra bằng `WebDriverWait(driver, 3).until(EC.alert_is_present())` ném `TimeoutException`, và truy cập trực tiếp `driver.switch_to.alert` ném `NoAlertPresentException`.
- **Kết quả mong đợi:** Ứng dụng không lưu ảnh rỗng và không hiện hộp thoại thông báo.
- **Hàm tự động:** `test_luu_khi_chua_ve_khong_hien_hop_thoai_alert`

## 5. Cách chạy và xuất báo cáo HTML

Chạy riêng tuần 8:

```powershell
pytest tuan-08/test_drawing.py -v
```

Chạy toàn bộ bộ kiểm thử (T4–T8) và xuất báo cáo HTML gói gọn 1 file:

```powershell
pytest tuan-04 tuan-05 tuan-06 tuan-07 tuan-08 --html=tuan-08/report.html --self-contained-html -v
```

## 6. Ghi chú kiểm chứng

- Chạy riêng tuần 8: **3/3 PASSED trong 65.92 giây**.
- Chạy toàn bộ suite T4–T8 xuất báo cáo HTML (`tuan-08/report.html`): **15/15 PASSED trong 256.45 giây (0:04:16)**.
- Ảnh minh chứng trong `tuan-08/anh/`:
  - `01_canvas_truoc_khi_ve.png`, `02_canvas_sau_ve_action_builder.png`, `03_canvas_sau_drag_gesture.png`, `04_hop_thoai_luu_thanh_cong.png`, `05_ket_qua_pytest_3_passed.png`, `06_xem_truoc_report_html.png`.
