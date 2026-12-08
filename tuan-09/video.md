# Video demo dự phòng 3 phút – Tuần 9 (Nhóm A1)

## 1. Link video demo

- **Trạng thái:** Đã chuẩn bị đầy đủ kịch bản và bộ test chạy ổn định 3/3 lần; nhóm quay màn hình theo kịch bản bên dưới và dán link Google Drive / YouTube (Unlisted) vào dòng sau trước buổi trình bày vòng 2:
- **Link video (nhóm điền sau khi quay):** `<Dán link Google Drive / YouTube tại đây>`
- **Thời lượng mục tiêu:** ~3 phút (phân giải tối thiểu 1080p, quay rõ cả cửa sổ emulator Android lẫn terminal `pytest`).

## 2. Kịch bản quay video dự phòng (3 phút)

| Mốc thời gian | Nội dung hiển thị | Lời dẫn ngắn |
|---|---|---|
| `0:00 – 0:25` | Giới thiệu kho mã `ktpm-class6`, kiểm tra `adb devices` thấy `emulator-5554` và Appium server đang lắng nghe cổng `4723` | Nhóm App 1 (Team A1) kiểm thử tự động ứng dụng Swag Labs Android bằng Appium 2 + UiAutomator2 + Python + pytest. |
| `0:25 – 1:10` | Chạy `pytest tuan-05/test_login.py tuan-06/test_sort_products.py -v` trên màn hình chia đôi (terminal + emulator) | Trình diễn Đăng nhập (3 ca: hợp lệ, tài khoản bị khóa, bỏ trống mật khẩu) và Sắp xếp sản phẩm (`Price low→high`, `Name Z→A`, `TimeoutException`). |
| `1:10 – 2:00` | Chạy nhanh các chức năng `tuan-07` (Chi tiết sản phẩm & `back`), `tuan-08` (`DRAWING` + `switch_to.alert`), `tuan-09` (`YOUR CART`) | Giải thích thao tác cuộn `mobile: scrollGesture`, vẽ nét bằng `ActionBuilder`/`PointerInput`, kiểm tra giỏ hàng bằng `find_elements` + XPath. |
| `2:00 – 2:35` | Mở báo cáo HTML tự chứa (`tuan-08/report.html` / `tuan-11/report.html`) trên trình duyệt, lọc PASSED và xem chi tiết thời gian chạy | Trình bày khả năng chạy toàn bộ bộ kiểm thử bằng một câu lệnh và xuất báo cáo trực quan. |
| `2:35 – 3:00` | Kết thúc với `tuan-09/run_log.md` (3/3 lần chạy ổn định) | Tóm tắt bài học và kết thúc video dự phòng. |

## 3. Lệnh gợi ý khi quay

```powershell
# Cửa sổ 1: Appium server
appium

# Cửa sổ 2: Chạy demo nhanh và xuất báo cáo HTML
.\.venv\Scripts\Activate.ps1
pytest tuan-05 tuan-06 tuan-07 tuan-08 tuan-09 --html=tuan-09/demo_report.html --self-contained-html -v
```
