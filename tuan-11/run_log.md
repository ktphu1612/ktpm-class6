# Nhật ký chạy ổn định 3 lần liên tiếp – Bộ Page Object Model Tuần 11 (Nhóm A1)

## 1. Phạm vi & cấu hình chạy

- **Bộ kiểm thử:** `tuan-11/tests/test_pom_swaglabs.py` (**14 test case** bao trọn Đăng nhập + 5 chức năng Tuần 6–10 trên kiến trúc Page Object Model).
- **Lệnh chạy:**
  ```powershell
  pytest tuan-11/tests --html=tuan-11/report.html --self-contained-html -v
  ```
- **Môi trường:** Emulator Android `Pixel_7` (`emulator-5554`, Android 14, `-gpu swiftshader_indirect`), Appium Server `3.8.0` (`uiautomator2`), Python `3.12.7`, pytest `9.2.0`, pytest-html `4.2.0`.
- **Fixture tối ưu:** `driver` dùng `scope="session"` (mở 1 phiên Appium duy nhất cho mỗi đợt chạy) kết hợp `app_sach` dùng `scope="function"` (khởi động lại tiến trình Swag Labs sạch trước mỗi bài và trả hướng màn hình về `PORTRAIT`).

## 2. Kết quả 3 lần chạy liên tiếp

| Lần chạy | Số ca kiểm thử | Kết quả | Thời gian | Tỷ lệ đạt |
|---|---:|---|---:|---:|
| Lần 1 | 14 | **14/14 PASSED** | 200.20s (`0:03:20`) | 100% |
| Lần 2 | 14 | **14/14 PASSED** | 202.87s (`0:03:22`) | 100% |
| Lần 3 *(xuất `report.html`)* | 14 | **14/14 PASSED** | 197.74s (`0:03:17`) | 100% |
| **Tổng cộng** | **42 lượt** | **42/42 PASSED** | **Trung bình ~200s / lượt** | **100%** |

## 3. Bảng chi tiết từng ca kiểm thử qua 3 lần chạy

| # | Hàm kiểm thử (POM) | Chức năng | Lần 1 | Lần 2 | Lần 3 |
|---:|---|---|---|---|---|
| 01 | `test_pom_01_dang_nhap_thanh_cong` | Đăng nhập (T5) | PASSED | PASSED | PASSED |
| 02 | `test_pom_02_dang_nhap_tai_khoan_bi_khoa` | Đăng nhập (T5) | PASSED | PASSED | PASSED |
| 03 | `test_pom_03_dang_nhap_bo_trong_mat_khau` | Đăng nhập (T5) | PASSED | PASSED | PASSED |
| 04 | `test_pom_04_sap_xep_gia_thap_den_cao` | Sắp xếp (T6) | PASSED | PASSED | PASSED |
| 05 | `test_pom_05_sap_xep_ten_z_den_a` | Sắp xếp (T6) | PASSED | PASSED | PASSED |
| 06 | `test_pom_06_sap_xep_tieu_chi_sai_nem_timeout_va_huy` | Sắp xếp (T6) | PASSED | PASSED | PASSED |
| 07 | `test_pom_07_chi_tiet_doi_chieu_cuon_them_gio_va_back` | Chi tiết SP (T7) | PASSED | PASSED | PASSED |
| 08 | `test_pom_08_chi_tiet_phan_tu_cu_nem_stale_element` | Chi tiết SP (T7) | PASSED | PASSED | PASSED |
| 09 | `test_pom_09_drawing_ve_action_builder_va_clear` | DRAWING (T8) | PASSED | PASSED | PASSED |
| 10 | `test_pom_10_drawing_ve_drag_gesture_va_luu_alert` | DRAWING (T8) | PASSED | PASSED | PASSED |
| 11 | `test_pom_11_gio_hang_them_hai_xoa_mot_va_tiep_tuc` | YOUR CART (T9) | PASSED | PASSED | PASSED |
| 12 | `test_pom_12_gio_hang_trong_khong_co_san_pham` | YOUR CART (T9) | PASSED | PASSED | PASSED |
| 13 | `test_pom_13_xoay_man_hinh_portrait_va_landscape` | Xoay màn hình (T10) | PASSED | PASSED | PASSED |
| 14 | `test_pom_14_khoa_xoay_mac_dinh_nem_invalid_element_state` | Xoay màn hình (T10) | PASSED | PASSED | PASSED |

## 4. Minh chứng đính kèm

- Báo cáo HTML tự chứa: `tuan-11/report.html`
- Ảnh chụp báo cáo HTML: `tuan-11/anh/01_report_html_14_passed.png`
- Ảnh tổng hợp 3 lần chạy terminal: `tuan-11/anh/02_ket_qua_3_lan_chay_pom.png`
