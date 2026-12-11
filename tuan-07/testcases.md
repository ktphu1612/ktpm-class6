# Test cases – Tuần 7 – Chức năng Chi tiết sản phẩm & quay lại (Nhóm A1)

## 1. Thông tin chung

| Mục | Nội dung |
|---|---|
| Ứng dụng | Swag Labs (Android) |
| Màn hình kiểm thử | `PRODUCTS` → Chi tiết sản phẩm (`test-Inventory item page`) → quay lại `PRODUCTS` |
| Công cụ | Appium 2 + UiAutomator2, Python + pytest |
| Tài liệu `selenium-python` áp dụng | `3.6 History and location`, `5.1 Explicit Waits`, `7.19 Remote WebDriver`, `7.1 Exceptions` |
| API / hàm chính sử dụng | `click`, `text`, `back`, `WebDriverWait`, `mobile: scrollGesture`, `AppiumBy.ANDROID_UIAUTOMATOR`, `StaleElementReferenceException` |
| Thiết bị | Android emulator `Pixel_7` (`emulator-5554`) |
| Tài khoản | `standard_user` / `secret_sauce` |
| Phạm vi | 4 test case cho chức năng Chi tiết sản phẩm & quay lại (gồm cả trường hợp ngoại lệ, không dùng `time.sleep`) |

## 2. Điều kiện chung & Locator kiểm chứng trên app thật

- Appium server đang chạy tại `http://127.0.0.1:4723`, thiết bị `emulator-5554` sẵn sàng.
- Mỗi test case đều bắt đầu ở trạng thái đăng nhập sạch (danh sách `PRODUCTS` mặc định `Name (A to Z)`) và tự đăng xuất ở khối `finally`.
- Không dùng `time.sleep()`.
- Locator trên màn Chi tiết sản phẩm đã kiểm tra từ cây UI thật:
  - Khung màn chi tiết: `AppiumBy.ACCESSIBILITY_ID` → `test-Inventory item page`
  - Nút quay lại: `AppiumBy.ACCESSIBILITY_ID` → `test-BACK TO PRODUCTS`
  - Khung tên & mô tả: `AppiumBy.ACCESSIBILITY_ID` → `test-Description` (`TextView[1]` là tên sản phẩm, `TextView[2]` là mô tả)
  - Giá sản phẩm: `AppiumBy.ACCESSIBILITY_ID` → `test-Price`
  - Nút thêm giỏ hàng (cần cuộn xuống mới thấy): `AppiumBy.ACCESSIBILITY_ID` → `test-ADD TO CART` (sau khi bấm đổi thành `test-REMOVE`)
  - Giỏ hàng góc trên phải: `AppiumBy.ACCESSIBILITY_ID` → `test-Cart`

## 3. Danh sách test case

| ID | Tên test case | Loại | Mục tài liệu minh họa | Kết quả mong đợi tóm tắt |
|---|---|---|---|---|
| TC-DETAIL-01 | Mở chi tiết sản phẩm đầu tiên, đối chiếu tên/giá và quay lại bằng `driver.back()` | Hợp lệ | `3.6`, `5.1`, `7.19` | Tên và giá ở màn chi tiết khớp với danh sách; `driver.back()` đưa về `PRODUCTS` |
| TC-DETAIL-02 | Cuộn màn chi tiết bằng `mobile: scrollGesture` và bấm `ADD TO CART` | Hợp lệ | `5.1`, `7.19` | Cuộn thấy nút `ADD TO CART`; sau khi bấm nút đổi sang `REMOVE` và badge giỏ hiện `1` |
| TC-DETAIL-03 | Cuộn tìm sản phẩm cuối cùng bằng `AppiumBy.ANDROID_UIAUTOMATOR` (`UiScrollable`) | Hợp lệ | `3.6`, `5.1`, `7.19` | Cuộn tới `Test.allTheThings() T-Shirt (Red)`, mở chi tiết đúng giá `$15.99`, `back()` về `PRODUCTS` |
| TC-DETAIL-04 | Truy cập phần tử màn cũ ném `StaleElementReferenceException` & tìm sản phẩm không tồn tại ném `TimeoutException` | Ngoại lệ / Sai | `5.1`, `7.1` | Phần tử lưu trước khi chuyển màn ném `StaleElementReferenceException`; tìm tên sai ném `TimeoutException` |

## 4. Chi tiết từng test case

### TC-DETAIL-01 – Mở chi tiết sản phẩm, đối chiếu tên & giá và quay lại bằng `driver.back()`

- **Các bước:**
  1. Đăng nhập vào `PRODUCTS`, đọc tên (`test-Item title`) và giá (`test-Price`) của sản phẩm đầu tiên (`Sauce Labs Backpack`, `$29.99`).
  2. Bấm `click()` vào tiêu đề sản phẩm để mở màn hình chi tiết.
  3. Chờ `test-Inventory item page` và `test-BACK TO PRODUCTS` hiển thị bằng `WebDriverWait`.
  4. Đọc tên sản phẩm trong `test-Description` và giá trong `test-Price` bằng `.text`, đối chiếu với bước 1.
  5. Gọi `driver.back()` để điều hướng quay lại theo lịch sử màn hình Android.
  6. Chờ `test-PRODUCTS` hiển thị trở lại.
- **Kết quả mong đợi:** Tên và giá khớp 100%; `driver.back()` quay về đúng màn `PRODUCTS`.
- **Hàm tự động:** `test_mo_chi_tiet_doi_chieu_ten_gia_va_quay_lai`

---

### TC-DETAIL-02 – Cuộn màn chi tiết bằng `mobile: scrollGesture` và thêm vào giỏ

- **Các bước:**
  1. Mở chi tiết sản phẩm `Sauce Labs Backpack`.
  2. Gọi `driver.execute_script("mobile: scrollGesture", ...)` theo hướng `"down"` để cuộn xuống dưới màn hình.
  3. Chờ nút `test-ADD TO CART` sẵn sàng bấm (`EC.element_to_be_clickable`) và bấm.
  4. Chờ nút đổi thành `test-REMOVE` và kiểm tra badge số lượng trong `test-Cart` bằng `"1"`.
  5. Bấm `test-REMOVE` để trả giỏ về rỗng và bấm `test-BACK TO PRODUCTS` quay lại.
- **Kết quả mong đợi:** Cuộn tới đúng nút `ADD TO CART`, thêm được vào giỏ (số lượng hiện `1`), xóa xong quay về `PRODUCTS`.
- **Hàm tự động:** `test_cuon_chi_tiet_bang_scroll_gesture_va_them_vao_gio`

---

### TC-DETAIL-03 – Tìm sản phẩm nằm ngoài màn hình bằng `ANDROID_UIAUTOMATOR` (`UiScrollable`)

- **Các bước:**
  1. Trên màn `PRODUCTS`, dùng `AppiumBy.ANDROID_UIAUTOMATOR` với chuỗi `new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().text("Test.allTheThings() T-Shirt (Red)"))`.
  2. Bấm mở chi tiết sản phẩm vừa cuộn tới.
  3. Kiểm tra tên là `Test.allTheThings() T-Shirt (Red)` và giá là `$15.99`.
  4. Gọi `driver.back()` quay lại `PRODUCTS`.
- **Kết quả mong đợi:** Cuộn tự động tới sản phẩm nằm ở cuối danh sách, hiển thị đúng chi tiết và quay lại ổn định.
- **Hàm tự động:** `test_cuon_tim_san_pham_cuoi_bang_uiautomator`

---

### TC-DETAIL-04 – Kiểm chứng `StaleElementReferenceException` và sản phẩm không tồn tại

- **Các bước:**
  1. Ở màn `PRODUCTS`, bấm mở màn hình chi tiết sản phẩm và lưu tham chiếu phần tử `o_nut_quay_lai` (`test-BACK TO PRODUCTS`).
  2. Gọi `driver.back()` để đóng (pop) màn hình chi tiết khỏi ngăn xếp điều hướng và chờ `test-PRODUCTS` hiển thị trở lại.
  3. Cố tương tác `o_nut_quay_lai.click()` trên phần tử thuộc màn chi tiết đã bị gỡ khỏi cây UI → xác nhận Appium/UiAutomator2 ném `StaleElementReferenceException`.
  4. Dùng `WebDriverWait(driver, 3)` tìm phần tử không tồn tại qua `AppiumBy.ANDROID_UIAUTOMATOR` (`new UiSelector().text("San Pham Khong Ton Tai 999")`) → xác nhận ném `TimeoutException`.
- **Kết quả mong đợi:** Cả 2 ngoại lệ (`StaleElementReferenceException` và `TimeoutException`) được bắt và kiểm chứng chính xác bằng `pytest.raises`.
- **Hàm tự động:** `test_phan_tu_cu_nem_stale_element_va_tim_san_pham_sai`

## 5. Cách chạy & xuất báo cáo HTML

```powershell
# Chạy bằng pytest và xuất báo cáo HTML riêng cho tuần 7
pytest tuan-07/test_product_detail.py --html=tuan-07/report.html --self-contained-html -v

# Hoặc chạy trực tiếp bằng Python (tự động gọi pytest và xuất tuan-07/report.html)
python tuan-07/test_product_detail.py
```

## 6. Ghi chú kiểm chứng

- Chạy thực tế trên emulator `Pixel_7` (`emulator-5554`) + Appium `3.8.0`: **4/4 PASSED**, báo cáo HTML tự chứa lưu tại `tuan-07/report.html` (kèm tiêu đề tiếng Việt, thông tin nhóm và cột mô tả từng test case cấu hình ở `tuan-07/conftest.py`).
- Ảnh minh chứng trong `tuan-07/anh/`:
  - `01_man_chi_tiet_san_pham.png`
  - `02_chi_tiet_cuon_va_them_gio.png`
  - `03_chi_tiet_san_pham_cuoi.png`
  - `04_ket_qua_pytest_4_passed.png`
