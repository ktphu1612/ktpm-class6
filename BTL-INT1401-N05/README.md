# BTL Kiểm thử phần mềm · INT1401 · Nhóm N05

**GitHub (Public):** https://github.com/ktphu1612/ktpm-class6/tree/main/BTL-INT1401-N05 · **Jira:** [Board N05 #42](https://dinhvanthanh22032005.atlassian.net/jira/software/projects/N05/boards/42)  
**Hệ thống kiểm thử:** Sauce Labs My Demo App Android `2.3.0 (build 27)` ([Release.json](Nguon/Release.json) · [MoTa.txt](Nguon/MoTa.txt))  
**Phạm vi:** Kiểm thử hộp đen & tự động hóa Appium (`71` ca, 5 thành viên × 3 module). **Miễn Kiểm thử hộp trắng và Kiểm thử sau sửa** theo thống nhất của giảng viên (`15/15` mục áp dụng).

## Hồ sơ nộp & xem nhanh

- [Hồ sơ Excel tổng hợp](HoSo/INT1401_Nhom05_HoSoKiemThu.xlsx) (16 sheet)
- [Đặc tả yêu cầu (SRS)](HoSo/INT1401_Nhom05_DacTaYeuCau.docx) · [Kế hoạch kiểm thử](HoSo/INT1401_Nhom05_KeHoachKiemThu.docx) · [Báo cáo tổng kết](HoSo/INT1401_Nhom05_BaoCaoTongKet.docx)
- [Dashboard thống kê ngoại tuyến](Dashboard.html) · [Nhật ký thực hiện](NhatKy/NhatKy_N05.docx) · [Đối chiếu Jira](NhatKy/DoiChieuJira.md)

## Phân công 5 thành viên (3 module / người)

| Thành viên | MSSV | 3 module phụ trách | Yêu cầu | Ca kiểm thử | Kịch bản auto |
|---|---|---|---|---|---|
| Kiều Thiên Phú | A48546 | Đăng nhập / Đăng xuất / Trạng thái phiên | YC-13–18 | TC-27–35 | [test_login.py](kichban_tu_dong/test_login.py) |
| Bùi Anh Minh | A48942 | Danh mục / Sắp xếp / Chi tiết | YC-19–24 | TC-36–44 | [test_catalog.py](kichban_tu_dong/test_catalog.py) |
| Nguyễn Vũ Khanh | A48376 | Thêm giỏ / Đổi số lượng / Xóa + khung chung | YC-01–12 | TC-01–26 | [test_cart.py](kichban_tu_dong/test_cart.py) |
| Đinh Văn Thanh | A48268 | Giao hàng / Thanh toán / Xác nhận đơn + Jira | YC-25–30 | TC-45–53, TC-63–70 | [test_checkout_a48268.py](kichban_tu_dong/test_checkout_a48268.py) |
| Lê Văn Việt | A49047 | Đánh giá / WebView / Vị trí | YC-31–36 | TC-54–62, TC-71 | [test_extras.py](kichban_tu_dong/test_extras.py) |

*Ghi chú phạm vi chung:* `TC-25` kiểm thử luồng E2E đặt đơn mẫu (`YC-37`); `TC-26` kiểm thử trường hợp mở Geo Location khi máy ảo không có GMS (`YC-36`).

## Kết quả kiểm thử & lỗi phát hiện

- **Tổng hợp 71 ca** (tính theo lượt gần nhất đúng môi trường thiết kế): **65 Đạt (91,55%) · 4 Không đạt · 1 Bị chặn (`TC-58`) · 1 Chờ xác nhận (`TC-26`)**. *(Nếu xét trên máy ảo thiếu GMS sẽ giảm còn 62 Đạt do `TC-61, TC-62, TC-71` yêu cầu GMS).*
- **Tự động hóa:** `70/71` ca (`98,59%`) đã viết script trong [kichban_tu_dong/](kichban_tu_dong/) theo mẫu **3A** (`# Arrange` / `# Act` / `# Assert`), bằng chứng lưu theo từng thành viên tại [BangChung/](BangChung/) và [anh/](anh/).

| Mã lỗi | Mức độ / Trạng thái | Ca liên quan | Tóm tắt & bằng chứng |
|---|---|---|---|
| **BUG-02** | Nghiêm trọng · Đã xác nhận | `TC-38` | Crash `NullPointerException` khi mở thẻ thứ 2 (*Sauce Labs Backpack (green)*) — [anh/BUG-02.png](anh/BUG-02.png) |
| **BUG-03** | Chờ duyệt quy tắc `YC-27` | `TC-49, TC-66` | Biểu mẫu thẻ cho qua hạn nhập `1320` hoặc hạn đã qua `01/20` — [anh/BUG-03.png](anh/BUG-03.png) |
| **BUG-04** | Chờ duyệt quy tắc `YC-27` | `TC-69` | Biểu mẫu thẻ chấp nhận Security Code chỉ có 2 chữ số (`12`) — [anh/BUG-04.png](anh/BUG-04.png) |
| **BUG-01** | Tạm hoãn · Chờ duyệt `YC-36` | `TC-26` | Ứng dụng dừng khi mở Geo Location trên AVD không có GMS — [anh/BUG-01.png](anh/BUG-01.png) |

*Lưu ý `TC-58`:* Mở `http://example.com` qua WebView báo `ERR_NAME_NOT_RESOLVED` (trong khi `https://example.com` ở `TC-59` mở được), giữ trạng thái **Bị chặn** chờ xác nhận chính sách HTTP.

## Tự động hóa (3A), CI/CD & Jira

- **1 luồng tự động hóa & CI/CD:** Workflow `.github/workflows/n05.yml` tự động dựng máy ảo Android 14 (Google APIs), cài APK `2.3.0 (27)`, chạy `pytest` (`Appium 3.8.0` + `UiAutomator2 8.7.0`) trên mỗi Pull Request và khi merge `main`, xuất artifact `N05-API34` / `N05-main` (báo cáo HTML, JUnit XML, Allure, ảnh & log).
- **Jira:** Đã tạo dự án `N05` trên [Jira Board #42](https://dinhvanthanh22032005.atlassian.net/jira/software/projects/N05/boards/42) (`5` Epic, `37` Story `YC-01..37`, `70` Task `TC-01..71` trừ `TC-26`, và `3` Bug `N05-76..78` tương ứng `BUG-02..04`; `BUG-01` ghi nhận chờ duyệt ở Story `N05-114`). Xem bảng đối chiếu tại [NhatKy/DoiChieuJira.md](NhatKy/DoiChieuJira.md).

## Chạy lại nhanh

```powershell
# 1. Cài phụ thuộc & chạy toàn bộ bộ kiểm thử tự động (cần emulator + Appium đang chạy ở cổng 4731)
python -m pip install -r kichban_tu_dong/requirements.txt
python -m pytest kichban_tu_dong -v -rxXs --junitxml="ketqua/result.xml" --html="ketqua/index.html" --self-contained-html

# 2. Sinh lại Dashboard thống kê ngoại tuyến từ file Excel
python tao_dashboard.py
```
