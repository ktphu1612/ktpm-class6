# Test cases – Tuần 10 – Chức năng Xoay màn hình Portrait / Landscape (Nhóm A1)

## 1. Thông tin chung

| Mục | Nội dung |
|---|---|
| Ứng dụng | Swag Labs (Android) |
| Màn hình kiểm thử | `PRODUCTS` và màn Chi tiết sản phẩm (`test-Inventory item page`) |
| Công cụ | Appium 2 + UiAutomator2, Python + pytest |
| Tài liệu `selenium-python` áp dụng | `7.19 Remote WebDriver`, `7.20 WebElement`, `8.7 Screenshot` |
| API / hàm chính sử dụng | `orientation`, `get_window_size`, `size`, `location`, `save_screenshot`, `WebDriverWait` |
| Thiết bị | Android emulator `Pixel_7` (`emulator-5554`, độ phân giải `1080×2400`) |
| Phạm vi | 3 test case kiểm thử xoay màn hình dọc/ngang, kiểm tra hình học phần tử (`size`, `location`), chụp ảnh `save_screenshot` và kiểm chứng cơ chế khóa xoay mặc định của app |

## 2. Phát hiện kỹ thuật quan trọng trên Swag Labs Android

Qua kiểm chứng thực tế bằng `adb shell dumpsys activity activities` và xoay trực tiếp trên `Pixel_7` (Android 14):
1. `com.swaglabsmobileapp/.MainActivity` khai báo `requestedOrientation=SCREEN_ORIENTATION_PORTRAIT` trong manifest. Ở cấu hình mặc định (`wm set-ignore-orientation-request false`), lệnh `driver.orientation = "LANDSCAPE"` ném `InvalidElementStateException` (kiểm chứng ở `TC-ORIENT-03`).
2. Khi bật `adb -s emulator-5554 shell wm set-ignore-orientation-request true`, thiết bị xoay thật sang `LANDSCAPE` (`2400×1080`, ứng dụng hiển thị letterbox căn giữa ở khung ngang). Đáng chú ý, do Android khởi tạo lại Activity khi đổi hướng, Swag Labs bị reset bộ nhớ phiên về màn `Login` khi xoay giữa chừng — đây là một phát hiện lỗi trải nghiệm thực tế (state loss on rotation) được nhóm ghi nhận rõ trong báo cáo.

## 3. Danh sách test case

| ID | Tên test case | Loại | Mục tài liệu minh họa | Kết quả mong đợi tóm tắt |
|---|---|---|---|---|
| TC-ORIENT-01 | Xoay `PRODUCTS` giữa `PORTRAIT` và `LANDSCAPE`, đối chiếu `get_window_size`, `size`, `location` và `save_screenshot` | Hợp lệ | `7.19`, `7.20`, `8.7` | Cửa sổ đổi `1080×2400` ↔ `2400×1080`; ghi nhận app reset về Login khi xoay, đăng nhập lại trên `LANDSCAPE` thấy `size` & `location` cập nhật đúng và chụp ảnh cả 2 chiều |
| TC-ORIENT-02 | Mở và kiểm tra màn Chi tiết sản phẩm ở chế độ `LANDSCAPE` | Hợp lệ | `7.19`, `7.20`, `8.7` | Đăng nhập và mở `Sauce Labs Backpack` ở màn ngang; `test-BACK TO PRODUCTS` và `test-Inventory item page` hiển thị hợp lệ, chụp `save_screenshot` |
| TC-ORIENT-03 | Cấu hình mặc định (khóa dọc của app) từ chối `LANDSCAPE` bằng `InvalidElementStateException` | Ngoại lệ / Đặc thù | `7.19`, `7.1` | Khi `ignore-orientation-request = false`, `driver.orientation = "LANDSCAPE"` ném `InvalidElementStateException` và app giữ nguyên `PORTRAIT` |

## 4. Cách chạy

```powershell
pytest tuan-10/test_orientation.py -v
```

## 5. Ghi chú kiểm chứng

- Chạy thực tế trên emulator `Pixel_7` (`emulator-5554`, `1080×2400`) + Appium `3.8.0`: **3/3 PASSED trong 62.03 giây**.
- Ảnh minh chứng trong `tuan-10/anh/`:
  - `01_products_portrait.png` (`1080×2400`)
  - `02_products_landscape.png` (`2400×1080`)
  - `03_chi_tiet_landscape.png` (Chi tiết sản phẩm ở màn ngang)
  - `04_ket_qua_pytest_3_passed.png`
