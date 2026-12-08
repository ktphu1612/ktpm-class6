# Test cases – Tuần 9 – Chức năng Màn giỏ hàng (YOUR CART) (Nhóm A1)

## 1. Thông tin chung

| Mục | Nội dung |
|---|---|
| Ứng dụng | Swag Labs (Android) |
| Màn hình kiểm thử | `PRODUCTS` → `YOUR CART` (`test-Cart Content`) |
| Công cụ | Appium 2 + UiAutomator2, Python + pytest |
| Tài liệu `selenium-python` áp dụng | `5.1 Explicit Waits`, `7.20 WebElement`, `4.3 By XPath` |
| API / hàm chính sử dụng | `AppiumBy.ACCESSIBILITY_ID`, `AppiumBy.XPATH`, `find_elements`, `text`, `click`, `WebDriverWait`, `EC.visibility_of_element_located` |
| Thiết bị | Android emulator `Pixel_7` (`emulator-5554`) |
| Phạm vi | 3 test case cho màn hình `YOUR CART` (gồm cả trường hợp biên giỏ hàng trống) + kiểm thử ổn định 3 lần chạy liên tiếp |

## 2. Locator kiểm chứng trên màn hình `YOUR CART`

- Biểu tượng giỏ hàng: `AppiumBy.ACCESSIBILITY_ID` → `test-Cart` (badge số lượng nằm ở `.//android.widget.TextView`)
- Khung danh sách giỏ hàng: `AppiumBy.ACCESSIBILITY_ID` → `test-Cart Content`
- Tiêu đề màn hình: `AppiumBy.XPATH` → `//android.widget.TextView[@text="YOUR CART"]`
- Từng dòng sản phẩm trong giỏ: `AppiumBy.ACCESSIBILITY_ID` → `test-Item`
  - Số lượng (`QTY`): `.//android.view.ViewGroup[@content-desc="test-Amount"]/android.widget.TextView`
  - Tên sản phẩm: `.//android.view.ViewGroup[@content-desc="test-Description"]/android.widget.TextView[1]`
  - Giá sản phẩm: `.//android.view.ViewGroup[@content-desc="test-Price"]/android.widget.TextView[1]`
  - Nút xóa món: `AppiumBy.ACCESSIBILITY_ID` → `test-REMOVE`
- Nút tiếp tục mua hàng: `AppiumBy.ACCESSIBILITY_ID` → `test-CONTINUE SHOPPING`

## 3. Danh sách test case

| ID | Tên test case | Loại | Mục tài liệu minh họa | Kết quả mong đợi tóm tắt |
|---|---|---|---|---|
| TC-CART-01 | Thêm 2 sản phẩm và đối chiếu đủ tên, giá, số lượng trong `YOUR CART` | Hợp lệ | `5.1`, `7.20`, `4.3` | Giỏ hàng hiển thị đúng 2 món (`Sauce Labs Backpack` `$29.99`, `Sauce Labs Bike Light` `$9.99`), mỗi món `QTY = 1`, badge = `2` |
| TC-CART-02 | Xóa 1 sản phẩm trong `YOUR CART` và bấm `CONTINUE SHOPPING` | Hợp lệ | `5.1`, `7.20`, `4.3` | Danh sách còn đúng 1 món (`Sauce Labs Bike Light`), badge giảm còn `1`; bấm `CONTINUE SHOPPING` quay lại `PRODUCTS` |
| TC-CART-03 | Mở `YOUR CART` khi giỏ trống (trường hợp biên) | Biên / Ngoại lệ | `5.1`, `7.20`, `4.3` | Không có phần tử `test-Item`, không có nút `test-REMOVE`, không có badge số lượng; vẫn bấm `CONTINUE SHOPPING` về `PRODUCTS` được |

## 4. Cách chạy

```powershell
pytest tuan-09/test_cart.py -v
```

## 5. Ghi chú kiểm chứng

- Chạy kiểm thử ổn định **3 lần liên tiếp** trên emulator `Pixel_7` (`emulator-5554`, `-gpu swiftshader_indirect`) + Appium `3.8.0`:
  - Lần 1: **3/3 PASSED** (`102.77s`)
  - Lần 2: **3/3 PASSED** (`105.61s`)
  - Lần 3: **3/3 PASSED** (`96.74s`)
- Chi tiết nhật ký chạy: `tuan-09/run_log.md`.
- Ảnh minh chứng trong `tuan-09/anh/`: `01_your_cart_2_san_pham.png`, `02_your_cart_sau_khi_xoa_con_1.png`, `03_your_cart_trong.png`, `04_ket_qua_pytest_3_lan_lien_tiep.png`.
