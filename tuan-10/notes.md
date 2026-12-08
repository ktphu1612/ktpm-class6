# Ghi chú tuần 10 – Xoay màn hình (Portrait / Landscape) & Tập dượt vòng 2 (Nhóm A1)

## 1. Mục tiêu và công việc đã làm

- Hoàn thiện **Chức năng 5 của Nhóm A1: Xoay màn hình (`Portrait / Landscape`)** trên màn `PRODUCTS` và Chi tiết sản phẩm (`tuan-10/test_orientation.py`, `tuan-10/testcases.md`), áp dụng đầy đủ 3 mục tài liệu `selenium-python` (`7.19 Remote WebDriver`, `7.20 WebElement`, `8.7 Screenshot`) và 6 hàm bắt buộc (`orientation`, `get_window_size`, `size`, `location`, `save_screenshot`, `WebDriverWait`).
- Chạy kiểm chứng đạt **3/3 PASSED trong 62.03 giây** trên emulator `Pixel_7`, lưu đủ ảnh chụp thật cả 2 chiều dọc & ngang trong `tuan-10/anh/`.
- Tổ chức tập dượt trình bày vòng 2 (nhóm App trình bày ở Tuần 11, lượt 1/4) và ghi lại các điểm cần chỉnh sửa.

## 2. Phát hiện thực tế khi kiểm thử xoay màn hình trên Swag Labs Android

1. **Khóa hướng màn hình trong manifest:** `com.swaglabsmobileapp/.MainActivity` khai báo `SCREEN_ORIENTATION_PORTRAIT`, vì vậy ở cấu hình mặc định Android, lệnh `driver.orientation = "LANDSCAPE"` ném `InvalidElementStateException` (kiểm chứng ở `TC-ORIENT-03`).
2. **Mất trạng thái phiên khi xoay (Activity recreation):** Khi bật cờ `wm set-ignore-orientation-request true` để xoay thật sang `2400×1080`, Android khởi tạo lại Activity khiến Swag Labs bị reset bộ nhớ phiên về màn `Login`, đồng thời hiển thị ở khung letterbox căn giữa (`width ≈ 763`).
3. **Bố cục ở chiều cao nhỏ (`height = 1080`):** Trên màn ngang, bàn phím ảo có thể che nút `LOGIN` (cần gọi `hide_keyboard()`) và ảnh sản phẩm chiếm trọn chiều cao khung nhìn nên cần `UiScrollable` để cuộn tới `test-Item title`.

## 3. Những điểm cần sửa sau buổi tập dượt vòng 2 (chuẩn bị trình bày Tuần 11)

1. **Rút ngắn thời gian demo trực tiếp (khống chế dưới 12 phút):** Khi chạy rời rạc từng file từ tuần 4–10, mỗi test mở một session Appium mới mất ~15–20s; cần **refactor toàn bộ sang Page Object + `pytest fixture` dùng chung phiên Appium** ở Tuần 11 để toàn bộ suite chạy gọn trong ~1–2 phút ngay trên lớp.
2. **Phân vai trình bày và hỏi đáp code rõ ràng giữa 4 thành viên:** Mỗi bạn phụ trách trực tiếp 1–2 Page Object / chức năng (A48546: kiến trúc POM + `BasePage`/Sort; A48942: `LoginPage` + `CartPage`; A48268: `ProductDetailPage` + Waits/Back; A49047: `DrawingPage` + Orientation/Fixture) để khi giảng viên hỏi ngẫu nhiên ai cũng giải thích trôi chảy dòng code của nhóm.
3. **Chủ động phòng sự cố môi trường khi demo:** Luôn kiểm tra trước `adb devices` (cố định `options.udid = "emulator-5554"`), bật sẵn Appium server trước giờ vào lớp, giữ sẵn báo cáo HTML (`tuan-11/report.html`) và video dự phòng (`tuan-09/video.md`).
4. **Sửa điểm lặp code locator giữa các tuần:** Hiện nếu Swag Labs đổi `test-Username` hay `test-Cart` thì phải sửa ở 6 file khác nhau (`tuan-05` → `tuan-10`); sang Tuần 11 gom toàn bộ vào `tuan-11/locators.py`.

## 4. Kết quả chạy kiểm thử tuần 10

```text
tuan-10/test_orientation.py::test_xoay_man_hinh_products_portrait_va_landscape PASSED [ 33%]
tuan-10/test_orientation.py::test_hien_thi_chi_tiet_san_pham_o_che_do_landscape PASSED [ 66%]
tuan-10/test_orientation.py::test_khoa_xoay_mac_dinh_cua_app_nem_invalid_element_state PASSED [100%]

3 passed in 62.03s (0:01:02)
```

Ảnh minh chứng trong `tuan-10/anh/`: `01_products_portrait.png`, `02_products_landscape.png`, `03_chi_tiet_landscape.png`, `04_ket_qua_pytest_3_passed.png`.

## 5. Ghi chú theo từng thành viên

- **A48546 (Trưởng nhóm – ktphu1612):** Phát hiện cờ `SCREEN_ORIENTATION_PORTRAIT` bằng `dumpsys activity`, viết `tuan-10/test_orientation.py` và kiểm chứng 3/3 PASSED cùng ảnh dọc/ngang thật.
- **A48942:** Viết `tuan-10/testcases.md`, đối chiếu bộ thuộc tính `size`, `location`, `get_window_size` và chuẩn bị bố cục slide vòng 2.
- **A48268 (Đinh Văn Thanh):** Bấm giờ buổi tập dượt vòng 2, tổng hợp 4 điểm cần cải thiện trước khi trình bày tuần 11.
- **A49047 (Lê Văn Việt):** Kiểm tra xử lý bàn phím ảo (`hide_keyboard`) và `UiScrollable` trên chế độ `LANDSCAPE`, đảm bảo `finally` luôn xoay trả về `PORTRAIT` và đặt lại `set-ignore-orientation-request false`.

## 6. Ghi chú về việc dùng AI

- Nhóm hỏi AI về nguyên nhân `InvalidElementStateException: Screen rotation cannot be changed` trên Android 14 và lệnh `adb shell wm set-ignore-orientation-request`.
- Khi chạy thực tế, nhóm tự phát hiện hiện tượng mất trạng thái đăng nhập khi xoay và ảnh hưởng của bàn phím ảo trên chiều cao `1080px`, từ đó tự viết cách kiểm chứng sát thực tế ứng dụng.
