# Nhật ký chạy ổn định 3 lần liên tiếp – Tuần 9 (Nhóm A1)

## 1. Môi trường kiểm thử

- Thiết bị: Android Emulator `Pixel_7` (`emulator-5554`, khởi động với `-no-window -no-audio -no-boot-anim -gpu swiftshader_indirect`)
- Appium Server: `3.8.0` (`http://127.0.0.1:4723`, driver `uiautomator2`)
- Python / pytest: `Python 3.12.7`, `pytest 9.2.0`, `Appium-Python-Client 6.1.4`
- Lệnh chạy lặp 3 lần liên tiếp: `pytest tuan-09/test_cart.py -v`

## 2. Các lỗi chập chờn (flaky) phát hiện trước khi đạt 3/3 và cách đã sửa

| Lỗi gặp phải khi chạy thử | Nguyên nhân gốc | Cách đã sửa |
|---|---|---|
| Appium kết nối nhầm thiết bị offline `127.0.0.1:16384` | Chỉ đặt `options.device_name` mà thiếu `options.udid`, nên khi máy có nhiều emulator trong `adb devices`, UiAutomator2 lấy nhầm thiết bị đầu tiên | Bổ sung `options.udid = DEVICE_NAME` cho toàn bộ các file kiểm thử từ `tuan-04` → `tuan-09` |
| `TimeoutException` chờ `test-Username` ở lượt chạy 2 | Bấm `test-RESET APP STATE` làm menu trượt đang đóng dở khi gọi tiếp `test-LOGOUT`, khiến phiên sau bị giữ nguyên trạng thái đã đăng nhập | Dùng `options.force_app_launch = True` và hàm `khoi_dong_lai_sach()` với `terminate_app` + `activate_app` có fallback 2 lần |
| Emulator `Pixel_7` tự thoát giữa chừng khi chạy lâu với GPU rời | Driver đồ họa Vulkan host không ổn định khi mở liên tiếp nhiều phiên | Chuyển sang chạy emulator với `-gpu swiftshader_indirect` và `-no-window` |

## 3. Kết quả 3 lần chạy liên tiếp sau khi sửa

| Lần chạy | Số ca kiểm thử | Kết quả | Thời gian | Ghi chú |
|---|---:|---|---:|---|
| Lần 1 | 3 | **3/3 PASSED** | 102.77s (`0:01:42`) | Không lỗi, trạng thái giỏ hàng sạch giữa các ca |
| Lần 2 | 3 | **3/3 PASSED** | 105.61s (`0:01:45`) | Ổn định hoàn toàn |
| Lần 3 | 3 | **3/3 PASSED** | 96.74s (`0:01:36`) | Ổn định hoàn toàn — đạt **9/9 lượt test PASSED (100%)** |

### Chi tiết từng bài kiểm thử qua 3 lần chạy

| Bài kiểm thử | Lần 1 | Lần 2 | Lần 3 |
|---|---|---|---|
| `test_them_hai_san_pham_va_doi_chieu_trong_man_your_cart` | PASSED | PASSED | PASSED |
| `test_xoa_san_pham_trong_your_cart_va_tiep_tuc_mua_hang` | PASSED | PASSED | PASSED |
| `test_mo_gio_hang_rong_khong_co_san_pham_va_nut_remove` | PASSED | PASSED | PASSED |

Ảnh terminal tổng hợp 3 lần chạy: `tuan-09/anh/04_ket_qua_pytest_3_lan_lien_tiep.png`.

## 4. Ghi nhận tổng thể bộ test từ Tuần 4 → Tuần 9

- Toàn bộ bộ test `tuan-04` → `tuan-08` đã được kiểm chứng **15/15 PASSED** trong `tuan-08/report.html` và vừa được đồng bộ thêm `options.udid = DEVICE_NAME` trong tuần 9 để chống lỗi đa thiết bị ADB.
- Sang Tuần 11, nhóm sẽ gom toàn bộ **Đăng nhập + 5 chức năng (T6–T10)** sang kiến trúc **Page Object Model** dùng `pytest fixture` chia sẻ driver sạch và chạy tiếp 3 lần liên tiếp toàn bộ suite.
