# Test cases – Tuần 6 – Chức năng Sắp xếp sản phẩm (Nhóm A1)

## 1. Thông tin chung

| Mục | Nội dung |
|---|---|
| Ứng dụng | Swag Labs (Android) |
| Package / Activity | `com.swaglabsmobileapp` / `com.swaglabsmobileapp.MainActivity` |
| Màn hình kiểm thử | `PRODUCTS` (Danh sách sản phẩm & hộp thoại `Sort items by...`) |
| Công cụ | Appium 2 + UiAutomator2, Python + pytest |
| Tài liệu `selenium-python` áp dụng | `5.1 Explicit Waits`, `5.2 Implicit Waits`, `7.5 Locate elements By`, `7.1 Exceptions` |
| API / hàm chính sử dụng | `webdriver.Remote`, `AppiumBy.ACCESSIBILITY_ID`, `WebDriverWait`, `EC.visibility_of_element_located`, `EC.element_to_be_clickable`, `implicitly_wait`, `find_elements`, `TimeoutException` |
| Thiết bị | Android emulator `Pixel_7` (`emulator-5554`) |
| Tài khoản dùng đăng nhập | `standard_user` / `secret_sauce` |
| Nhóm thực hiện | Nhóm App 1 (Team A1) |
| Phạm vi | 4 test case cho chức năng Sắp xếp sản phẩm (gồm 3 ca hợp lệ và 1 ca ngoại lệ `TimeoutException`) |

**Ngoài phạm vi tuần 6:** Chi tiết sản phẩm (tuần 7), màn hình `DRAWING` (tuần 8), màn hình giỏ hàng `YOUR CART` (tuần 9), xoay màn hình (tuần 10).

## 2. Điều kiện chung & Locator đã kiểm chứng trên app thật

- Ứng dụng Swag Labs đã cài trên thiết bị/máy ảo Android (`emulator-5554`).
- Appium server đang chạy tại `http://127.0.0.1:4723` với driver `uiautomator2`.
- Trước mỗi bài kiểm thử, ứng dụng được đưa về trạng thái sạch ở màn hình Đăng nhập, sau đó đăng nhập bằng `standard_user` / `secret_sauce` để vào màn hình `PRODUCTS` (mặc định sắp theo `Name (A to Z)`, sản phẩm đầu tiên là `Sauce Labs Backpack` – `$29.99`).
- **Không dùng `time.sleep`**; toàn bộ bước chờ đều dùng `WebDriverWait` (và minh họa `implicitly_wait` đúng quy tắc đặt lại về `0` ở `TC-SORT-03`).
- Các locator đã kiểm tra trực tiếp trên cây giao diện Swag Labs:
  - Màn hình sản phẩm: `AppiumBy.ACCESSIBILITY_ID` → `test-PRODUCTS`
  - Nút mở hộp thoại sắp xếp: `AppiumBy.ACCESSIBILITY_ID` → `test-Modal Selector Button`
  - Khung hộp thoại sắp xếp: `AppiumBy.ACCESSIBILITY_ID` → `Selector container`
  - Tên sản phẩm (nhiều phần tử): `AppiumBy.ACCESSIBILITY_ID` → `test-Item title`
  - Giá sản phẩm (nhiều phần tử): `AppiumBy.ACCESSIBILITY_ID` → `test-Price`
  - Các lựa chọn trong hộp thoại (`TextView`): `Name (A to Z)`, `Name (Z to A)`, `Price (low to high)`, `Price (high to low)`, `Cancel`

## 3. Danh sách test case

| ID | Tên test case | Loại | Mục tài liệu minh họa | Kết quả mong đợi tóm tắt |
|---|---|---|---|---|
| TC-SORT-01 | Sắp xếp theo giá từ thấp đến cao (`Price (low to high)`) | Hợp lệ | `5.1`, `7.5` | Sản phẩm đầu tiên là `Sauce Labs Onesie` (`$7.99`); danh sách giá hiển thị tăng dần |
| TC-SORT-02 | Sắp xếp theo tên từ Z đến A (`Name (Z to A)`) | Hợp lệ | `5.1`, `7.5` | Sản phẩm đầu tiên là `Test.allTheThings() T-Shirt (Red)`; danh sách tên hiển thị giảm dần Z → A |
| TC-SORT-03 | Sắp xếp theo giá từ cao đến thấp (`Price (high to low)`) kết hợp minh họa `implicitly_wait` | Hợp lệ | `5.2`, `7.5` | Sản phẩm đầu tiên là `Sauce Labs Fleece Jacket` (`$49.99`); danh sách giá hiển thị giảm dần; đặt lại `implicitly_wait(0)` an toàn |
| TC-SORT-04 | Tìm tiêu chí sắp xếp không tồn tại ném `TimeoutException` và bấm `Cancel` giữ nguyên thứ tự | Ngoại lệ / Sai | `5.1`, `7.1` | Chờ lựa chọn `"Price (invalid)"` ném `TimeoutException`; bấm `Cancel` đóng hộp thoại, màn `PRODUCTS` giữ nguyên danh sách cũ |

## 4. Chi tiết từng test case

### TC-SORT-01 – Sắp xếp theo giá từ thấp đến cao (`Price (low to high)`)

- **Mục tiêu:** Kiểm tra khi chọn `Price (low to high)`, danh sách sản phẩm được sắp xếp lại đúng theo giá tăng dần và sản phẩm rẻ nhất đứng đầu tiên.
- **Tiền điều kiện:** Đã đăng nhập thành công bằng `standard_user` / `secret_sauce` và đang ở màn hình `PRODUCTS` (mặc định đang ở `Name (A to Z)`).
- **Dữ liệu kiểm thử:** Lựa chọn sắp xếp = `Price (low to high)`.
- **Các bước thực hiện:**
  1. Đọc tên sản phẩm đầu tiên trước khi sắp xếp (`Sauce Labs Backpack`).
  2. Chờ nút sắp xếp `test-Modal Selector Button` có thể bấm (`EC.element_to_be_clickable`) và bấm mở hộp thoại.
  3. Chờ hộp thoại `Selector container` hiển thị (`EC.visibility_of_element_located`).
  4. Bấm vào lựa chọn `Price (low to high)`.
  5. Chờ hộp thoại đóng và danh sách sản phẩm cập nhật lại.
  6. Dùng `find_elements` lấy danh sách tên (`test-Item title`) và giá (`test-Price`) đang hiển thị trên màn hình.
- **Kết quả mong đợi:**
  - Sản phẩm đầu tiên là `Sauce Labs Onesie`.
  - Giá của sản phẩm đầu tiên là `$7.99` (giá thấp nhất trong 6 sản phẩm).
  - Các mức giá hiển thị thỏa mãn thứ tự tăng dần (`gia_so == sorted(gia_so)`).
- **Kịch bản tự động:** `test_sap_xep_gia_thap_den_cao`

---

### TC-SORT-02 – Sắp xếp theo tên từ Z đến A (`Name (Z to A)`)

- **Mục tiêu:** Kiểm tra khi chọn `Name (Z to A)`, danh sách sản phẩm được sắp xếp theo bảng chữ cái giảm dần từ Z đến A.
- **Tiền điều kiện:** Đã đăng nhập thành công và đang ở màn hình `PRODUCTS`.
- **Dữ liệu kiểm thử:** Lựa chọn sắp xếp = `Name (Z to A)`.
- **Các bước thực hiện:**
  1. Bấm nút sắp xếp `test-Modal Selector Button`.
  2. Chờ hộp thoại `Selector container` hiển thị.
  3. Chọn `Name (Z to A)`.
  4. Chờ danh sách sản phẩm cập nhật.
  5. Dùng `find_elements` đọc toàn bộ tên sản phẩm (`test-Item title`) đang hiển thị.
- **Kết quả mong đợi:**
  - Có ít nhất 2 sản phẩm hiển thị trên màn hình.
  - Sản phẩm đầu tiên là `Test.allTheThings() T-Shirt (Red)`.
  - Danh sách tên hiển thị đúng thứ tự giảm dần (`ten_hien_thi == sorted(ten_hien_thi, reverse=True)`).
- **Kịch bản tự động:** `test_sap_xep_ten_z_den_a`

---

### TC-SORT-03 – Sắp xếp theo giá từ cao đến thấp (`Price (high to low)`) với `implicitly_wait`

- **Mục tiêu:** Kiểm tra chức năng sắp xếp giá giảm dần, đồng thời minh họa cách dùng `driver.implicitly_wait(5)` (mục `5.2 Implicit Waits`) và nguyên tắc đặt lại `implicitly_wait(0)` trước khi chuyển sang `WebDriverWait`.
- **Tiền điều kiện:** Đã đăng nhập thành công và đang ở màn hình `PRODUCTS`.
- **Dữ liệu kiểm thử:** Lựa chọn sắp xếp = `Price (high to low)`, `implicitly_wait = 5` giây.
- **Các bước thực hiện:**
  1. Bật `driver.implicitly_wait(5)` và mở hộp thoại sắp xếp `test-Modal Selector Button`.
  2. Chọn `Price (high to low)`.
  3. Chờ danh sách cập nhật và dùng `find_elements` lấy danh sách tên và giá sản phẩm.
  4. Đặt lại `driver.implicitly_wait(0)` trong `finally` để không ảnh hưởng bước đăng xuất bằng `WebDriverWait`.
- **Kết quả mong đợi:**
  - Sản phẩm đầu tiên là `Sauce Labs Fleece Jacket` với giá `$49.99` (đắt nhất trong 6 sản phẩm).
  - Các mức giá hiển thị thỏa mãn thứ tự giảm dần (`gia_so == sorted(gia_so, reverse=True)`).
- **Kịch bản tự động:** `test_sap_xep_gia_cao_den_thap_voi_implicit_wait`

---

### TC-SORT-04 – Tìm tiêu chí sắp xếp không tồn tại ném `TimeoutException` và bấm `Cancel`

- **Mục tiêu:** Kiểm tra hành vi xử lý ngoại lệ theo mục `7.1 Exceptions`: khi chờ một phần tử/tiêu chí không tồn tại trong hộp thoại sắp xếp, `WebDriverWait` phải ném đúng `TimeoutException`; sau đó người dùng bấm `Cancel` thì hộp thoại đóng và thứ tự sản phẩm giữ nguyên.
- **Tiền điều kiện:** Đã đăng nhập thành công và đang ở màn hình `PRODUCTS`.
- **Dữ liệu kiểm thử:** Tiêu chí không hợp lệ = `"Price (invalid)"`, thời gian chờ tối đa = 3 giây.
- **Các bước thực hiện:**
  1. Ghi nhận tên sản phẩm đầu tiên hiện tại (`Sauce Labs Backpack`).
  2. Bấm nút `test-Modal Selector Button` để mở hộp thoại `Selector container`.
  3. Dùng `WebDriverWait(driver, 3)` chờ lựa chọn `"Price (invalid)"` hiển thị và kiểm tra ngoại lệ bằng `pytest.raises(TimeoutException)`.
  4. Bấm nút `Cancel` để đóng hộp thoại sắp xếp.
  5. Chờ màn hình `PRODUCTS` hiển thị trở lại và kiểm tra sản phẩm đầu tiên.
- **Kết quả mong đợi:**
  - `WebDriverWait` ném đúng `TimeoutException` sau ~3 giây (không bị treo vô hạn).
  - Sau khi bấm `Cancel`, hộp thoại biến mất và sản phẩm đầu tiên vẫn là `Sauce Labs Backpack`.
- **Kịch bản tự động:** `test_tieu_chi_sap_xep_khong_ton_tai_nem_timeout_va_huy`

## 5. Cách chạy bộ kiểm thử tuần 6

Từ thư mục gốc của kho mã:

```powershell
.\.venv\Scripts\Activate.ps1
pytest tuan-06/test_sort_products.py -v
```

Muốn lưu lại ảnh minh chứng các màn hình sau khi sắp xếp vào `tuan-06/anh/`:

```powershell
$env:SAVE_SCREENSHOTS = "1"
pytest tuan-06/test_sort_products.py -v
Remove-Item Env:SAVE_SCREENSHOTS
```

Kết quả mong đợi:

```text
4 passed
```

## 6. Ghi chú kiểm chứng

- Bộ test đã được chạy trực tiếp trên emulator `Pixel_7` (`emulator-5554`) cùng Appium server `3.8.0` + UiAutomator2.
- Kết quả: **4/4 PASSED** (`4 passed in 66.07s`).
- Ảnh minh chứng lưu trong `tuan-06/anh/`:
  - `01_sap_xep_gia_thap_den_cao.png` (Sauce Labs Onesie `$7.99` đứng đầu)
  - `02_sap_xep_ten_z_den_a.png` (`Test.allTheThings() T-Shirt (Red)` đứng đầu)
  - `03_sap_xep_gia_cao_den_thap.png` (Sauce Labs Fleece Jacket `$49.99` đứng đầu)
  - `04_hop_thoai_sap_xep.png` (Hộp thoại `Sort items by...` và nút `Cancel`)
  - `05_ket_qua_pytest_4_passed.png` (Kết quả terminal `pytest tuan-06/test_sort_products.py -v` – 4/4 PASSED)
