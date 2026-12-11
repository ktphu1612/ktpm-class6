# KTPM – Nhóm App 1 (Appium + Swag Labs)

Repo bài thực hành kiểm thử tự động trên ứng dụng **Swag Labs** (Android),
dùng **Appium + UiAutomator2**, viết bằng **Python + pytest**, tổ chức theo kiến trúc **Page Object Model (POM)**.

- **Nhóm thực hiện:** Nhóm App 1 (Team A1) — `A48546` (Trưởng nhóm), `A48942`, `A48268` (Đinh Văn Thanh), `A49047` (Lê Văn Việt)
- **Tài liệu tổng kết cuối môn:** [`bao_cao_cuoi.pdf`](bao_cao_cuoi.pdf) | [`tong_ket.md`](tong_ket.md) | [`tuan-11/slides.pdf`](tuan-11/slides.pdf) | [`tuan-11/report.html`](tuan-11/report.html)

## Tiến độ (Tuần 4 – Tuần 11)

| Tuần | Nhánh | Nội dung (Theo lộ trình Nhóm A1) | Kết quả kiểm chứng |
|---|---|---|---|
| 4 | `week-04` | Cài môi trường Appium và chạy smoke test đầu tiên (đủ 4 thành viên) | Hoàn thành, 1/1 PASSED |
| 5 | `week-05` | 3 test case cho chức năng Đăng nhập (`test_login.py`) | Hoàn thành, 3/3 PASSED |
| 6 | `week-06` | Chuyên đề `5.1`, `5.2`, `7.5`, `7.1`, Chức năng 1: **Sắp xếp sản phẩm** & Slide vòng 1 | Hoàn thành, 4/4 PASSED (66.07s) |
| 7 | `week-07` | Chuyên đề `3.6`, `5.1`, `7.19`, `7.1`, thí nghiệm có/không wait & Chức năng 2: **Chi tiết sản phẩm & quay lại** | Hoàn thành, 4/4 PASSED (83.36s) |
| 8 | `week-08` | Chuyên đề `7.2`, `3.5`, `7.20`, Chức năng 3: **Màn DRAWING & hộp thoại quyền** + Báo cáo HTML T4–T8 | Hoàn thành, 3/3 PASSED (65.92s) · Suite T4–T8: 15/15 PASSED |
| 9 | `week-09` | Chuyên đề `5.1`, `7.20`, `4.3`, Chức năng 4: **Màn giỏ hàng (`YOUR CART`)** + Chạy ổn định 3 lần liên tiếp | Hoàn thành, 3/3 PASSED × 3 lần (`102.77s`, `105.61s`, `96.74s`) |
| 10 | `week-10` | Chuyên đề `7.19`, `7.20`, `8.7`, Chức năng 5: **Xoay màn hình (`Portrait / Landscape`)** + Chạy thử Vòng 2 | Hoàn thành, 3/3 PASSED (62.03s) |
| 11 | `week-11` | Tái cấu trúc **Page Object Model (`6.1`–`6.4`)** toàn bộ 6 cụm chức năng (14 test POM), chạy ổn định 3 lần, Slide Vòng 2, Báo cáo cuối & Tổng kết | Hoàn thành, **14/14 PASSED × 3 lần (42/42 · 100%)** |

> Tổng số bài kiểm thử pytest thu thập được trong toàn bộ repo (`pytest --collect-only -q`): **35 bài** (21 bài theo từng tuần `tuan-04`–`tuan-10` + 14 bài Page Object `tuan-11/tests`). Không dùng `time.sleep()`.

## 1. Thông tin ứng dụng

- Ứng dụng: **Swag Labs** (Android)
- Package: `com.swaglabsmobileapp`
- Activity: `.MainActivity`
- Tải `.apk` tại: <https://github.com/saucelabs/sample-app-mobile/releases>
- Tài khoản dùng để kiểm thử:

| Tài khoản | Mật khẩu | Mục đích |
|---|---|---|
| `standard_user` | `secret_sauce` | Đăng nhập thành công |
| `locked_out_user` | `secret_sauce` | Kiểm tra tài khoản bị khoá |
| `standard_user` | *(để trống)* | Kiểm tra bắt buộc nhập mật khẩu |

## 2. Cấu trúc kho mã

```text
.
├─ requirements.txt                # thư viện Python cần cài (Appium, selenium, pytest, pytest-html)
├─ README.md                       # hướng dẫn cài đặt, chạy test và tổng quan dự án
├─ bao_cao_cuoi.pdf                # báo cáo cuối học phần (6 trang, bản nộp chính)
├─ tong_ket.md                     # tổng kết 8 tuần: mục tiêu, việc làm được, rút kinh nghiệm, AI
├─ tuan-04/
│  ├─ test_smoke.py                # smoke test: mở app, kiểm tra ô đăng nhập
│  ├─ notes.md                     # ghi chú tuần 4 (đủ 4 thành viên)
│  └─ anh/                         # ảnh chạy đạt của cả 4 thành viên (A48268, A48546, A48942, A49047)
├─ tuan-05/
│  ├─ test_login.py                # 3 test case Đăng nhập
│  ├─ testcases.md                 # mô tả 3 test case bằng lời
│  ├─ notes.md                     # ghi chú tuần 5
│  └─ anh/                         # ảnh kết quả chạy 3 test case + pytest 3 passed
├─ tuan-06/
│  ├─ test_sort_products.py        # 4 test case Sắp xếp sản phẩm (5.1, 5.2, 7.5, 7.1)
│  ├─ testcases.md                 # mô tả 4 test case Sắp xếp bằng lời
│  ├─ slides.pdf                   # slide trình bày vòng 1 (8 trang, bản nộp chính)
│  ├─ slides.pptx / slides.html    # bản PowerPoint và bản nguồn HTML
│  ├─ notes.md                     # ghi chú tuần 6
│  └─ anh/                         # ảnh màn hình sắp xếp & kết quả pytest 4/4 PASSED
├─ tuan-07/
│  ├─ test_product_detail.py       # 4 test case Chi tiết sản phẩm & quay lại (3.6, 5.1, 7.19, 7.1)
│  ├─ conftest.py                  # tùy biến tiêu đề, tóm tắt và cột mô tả cho tuan-07/report.html
│  ├─ report.html                  # báo cáo HTML tự chứa riêng cho tuần 7 (4/4 PASSED)
│  ├─ testcases.md                 # mô tả 4 test case Chi tiết sản phẩm
│  ├─ slides.pdf / slides.pptx     # slide trình bày tuần 7
│  ├─ notes.md                     # thí nghiệm có/không wait & ghi chú tuần 7
│  └─ anh/                         # ảnh chi tiết sản phẩm, cuộn, sản phẩm cuối & pytest 4/4 PASSED
├─ tuan-08/
│  ├─ test_drawing.py              # 3 test case Màn DRAWING & hộp thoại quyền (7.2, 3.5, 7.20)
│  ├─ testcases.md                 # mô tả 3 test case DRAWING
│  ├─ report.html                  # báo cáo HTML tự chứa toàn bộ 15 ca T4–T8 (15/15 PASSED)
│  ├─ notes.md                     # ghi chú tuần 8
│  └─ anh/                         # ảnh vùng vẽ trước/sau, hộp thoại quyền, alert lưu & pytest
├─ tuan-09/
│  ├─ test_cart.py                 # 3 test case Màn giỏ hàng YOUR CART (5.1, 7.20, 4.3)
│  ├─ testcases.md                 # mô tả 3 test case giỏ hàng
│  ├─ run_log.md                   # nhật ký chạy ổn định 3 lần liên tiếp (3/3 PASSED × 3)
│  ├─ video.md                     # kịch bản quay video demo ngắn 2–3 phút
│  ├─ notes.md                     # ghi chú tuần 9 & cải tiến độ ổn định (udid, force_app_launch)
│  └─ anh/                         # ảnh màn giỏ hàng & kết quả 3 lần chạy
├─ tuan-10/
│  ├─ test_orientation.py          # 3 test case Xoay màn hình Portrait/Landscape (7.19, 7.20, 8.7)
│  ├─ testcases.md                 # mô tả 3 test case xoay màn hình
│  ├─ notes.md                     # ghi chú tuần 10 & biên bản tập dượt Vòng 2
│  └─ anh/                         # ảnh dọc/ngang PRODUCTS, Chi tiết & pytest 3/3 PASSED
└─ tuan-11/
   ├─ locators.py                  # mục 6.4: gom toàn bộ locator của 6 màn hình Swag Labs
   ├─ elements.py                  # mục 6.3: descriptor BasePageElement (__set__ / __get__)
   ├─ conftest.py                  # pytest fixtures: session driver & function app_sach
   ├─ pages/                       # mục 6.2: BasePage, LoginPage, ProductsPage, ProductDetailPage, DrawingPage, CartPage
   ├─ tests/
   │  └─ test_pom_swaglabs.py      # mục 6.1: 14 test case Page Object bao trọn 6 cụm chức năng
   ├─ report.html                  # báo cáo HTML tự chứa bộ POM (14/14 PASSED)
   ├─ run_log.md                   # nhật ký chạy ổn định 3 lần liên tiếp (42/42 PASSED · 100%)
   ├─ slides.pdf                   # slide trình bày vòng 2 (10 trang, bản nộp chính)
   ├─ slides.pptx / slides.html    # bản PowerPoint và bản nguồn HTML
   ├─ bao_cao_cuoi.html            # bản nguồn HTML của bao_cao_cuoi.pdf
   ├─ notes.md                     # ghi chú tuần 11 & ánh xạ tài liệu 6.1–6.4
   └─ anh/                         # ảnh báo cáo HTML 14/14 PASSED & log 3 lần chạy POM
```

## 3. Cài đặt môi trường

### 3.1. Phần mềm bắt buộc

| Phần mềm | Phiên bản | Kiểm tra |
|---|---|---|
| Node.js | 18 trở lên | `node -v` |
| JDK | 17 | `java -version` |
| Android Studio | mới nhất | có `adb` trong `platform-tools` |
| Python | 3.10 trở lên (đã kiểm chứng trên 3.12.7) | `python --version` |
| Appium | 2 trở lên (đã kiểm chứng trên 3.8.0) | `appium --version` |

Thêm biến môi trường (Windows):

- `JAVA_HOME` → thư mục cài JDK 17
- `ANDROID_HOME` → `%LOCALAPPDATA%\Android\Sdk` (hoặc đường dẫn SDK thực tế)
- Thêm vào `PATH`: `%ANDROID_HOME%\platform-tools` và `%ANDROID_HOME%\emulator`

Mở terminal mới rồi kiểm tra:

```powershell
java -version
adb devices
```

### 3.2. Tạo và khởi động máy ảo Android (AVD)

Android Studio → **Device Manager** → **Create Virtual Device** → chọn **Pixel 7** (hoặc tương tự) → hệ điều hành **API 33 / 34** → Finish → bấm ▶ để khởi động.

> **Mẹo ổn định trên Windows (đã kiểm chứng):** nếu máy ảo chạy chậm hoặc treo do driver GPU, khởi động bằng chế độ đồ họa phần mềm:
> ```powershell
> emulator -avd Pixel_7 -no-boot-anim -gpu swiftshader_indirect
> ```

### 3.3. Cài Appium và driver

```powershell
npm install -g appium
appium driver install uiautomator2
appium driver list --installed
```

Kết quả mong đợi: danh sách có `uiautomator2`.

### 3.4. Cài ứng dụng Swag Labs

Tải `Android.SauceLabs.Mobile.Sample.app.2.7.1.apk` từ trang Releases, sau đó:

```powershell
adb -s emulator-5554 install -r "đường-dẫn\Android.SauceLabs.Mobile.Sample.app.2.7.1.apk"
```

Kiểm tra app đã cài:

```powershell
adb -s emulator-5554 shell pm list packages | findstr swaglabs
```

### 3.5. Cài thư viện Python

Tại thư mục gốc của repo:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 4. Cấu hình thiết bị (`DEVICE_NAME` & `options.udid`)

Chạy lệnh sau để lấy mã thiết bị đang trực tuyến:

```powershell
adb devices
```

Ví dụ:

```text
emulator-5554    device
```

Toàn bộ các bài kiểm thử từ `tuan-04` đến `tuan-11` đều cấu hình cả `options.device_name = DEVICE_NAME` và `options.udid = DEVICE_NAME` để Appium bám đúng thiết bị ngay cả khi trên máy đang có nhiều emulator hoặc thiết bị `offline`.

- Với `tuan-04` đến `tuan-10`: chỉnh biến `DEVICE_NAME` ở đầu từng file test nếu máy bạn dùng mã khác `emulator-5554`.
- Với bộ Page Object `tuan-11`: chỉ cần chỉnh 1 nơi duy nhất trong `tuan-11/conftest.py` (hoặc đặt biến môi trường `$env:DEVICE_NAME = "mã-máy"` trước khi chạy).

## 5. Chạy bài kiểm thử

### 5.1. Khởi động Appium server

Mở **một terminal riêng** và giữ nguyên terminal này:

```powershell
appium
```

### 5.2. Chạy bộ kiểm thử Page Object hoàn chỉnh (Khuyến nghị — Tuần 11)

Chạy toàn bộ 14 bài kiểm thử bao phủ cả 6 cụm chức năng và xuất báo cáo HTML tự chứa bằng 1 lệnh duy nhất:

```powershell
pytest tuan-11/tests --html=tuan-11/report.html --self-contained-html -v
```

Kết quả đã kiểm chứng: **14/14 PASSED** (~200 giây/lần), ổn định **3/3 lần chạy liên tiếp (42/42 PASSED)**.

### 5.3. Chạy lẻ theo từng tuần (Tuần 4 – Tuần 10)

```powershell
pytest tuan-04/test_smoke.py -v               # Tuần 4: Smoke test (1 bài)
pytest tuan-05/test_login.py -v               # Tuần 5: Đăng nhập (3 bài)
pytest tuan-06/test_sort_products.py -v       # Tuần 6: Sắp xếp sản phẩm (4 bài)
pytest tuan-07/test_product_detail.py -v      # Tuần 7: Chi tiết sản phẩm & quay lại (4 bài)
pytest tuan-08/test_drawing.py -v             # Tuần 8: Màn DRAWING & hộp thoại quyền (3 bài)
pytest tuan-09/test_cart.py -v                # Tuần 9: Màn giỏ hàng YOUR CART (3 bài)
pytest tuan-10/test_orientation.py -v         # Tuần 10: Xoay màn hình Portrait/Landscape (3 bài)
```

Xuất báo cáo HTML cho nhóm bài bất kỳ:

```powershell
pytest tuan-04 tuan-05 tuan-06 tuan-07 tuan-08 --html=tuan-08/report.html --self-contained-html -v
```

Kiểm tra danh sách toàn bộ 35 bài kiểm thử trong kho mã (không cần bật emulator):

```powershell
pytest --collect-only -q
```

## 6. Tóm tắt nội dung kiểm thử theo từng chức năng

| Cụm | Tuần | Mục `selenium-python` | File test | Số ca | Điểm kỹ thuật nổi bật |
|---|---|---|---|---|---|
| Smoke & Login | T4–T5 | `5.1`, `7.5` | `tuan-04/test_smoke.py`, `tuan-05/test_login.py` | 1 + 3 | Đọc lỗi qua `TextView` con trong `ViewGroup` `test-Error message` |
| Sắp xếp sản phẩm | T6 | `5.1`, `5.2`, `7.5`, `7.1` | `tuan-06/test_sort_products.py` | 4 | `WebDriverWait`, reset `implicitly_wait(0)`, bắt `TimeoutException` khi tiêu chí sai |
| Chi tiết sản phẩm | T7 | `3.6`, `5.1`, `7.19`, `7.1` | `tuan-07/test_product_detail.py` | 4 | `driver.back()`, `mobile: scrollGesture`, `UiScrollable`, kiểm chứng `StaleElementReferenceException` |
| Màn DRAWING & quyền | T8 | `7.2`, `3.5`, `7.20` | `tuan-08/test_drawing.py` | 3 | `ActionBuilder` + `PointerInput(touch)`, `mobile: dragGesture`, `switch_to.alert`, `element.screenshot()` |
| Giỏ hàng `YOUR CART` | T9 | `5.1`, `7.20`, `4.3` | `tuan-09/test_cart.py` | 3 | `find_elements` + XPath tương đối đọc từng khối `test-Item`, chạy ổn định 3 lần |
| Xoay màn hình | T10 | `7.19`, `7.20`, `8.7` | `tuan-10/test_orientation.py` | 3 | `driver.orientation`, `get_window_size()`, `size`, `location`, `save_screenshot()`, `InvalidElementStateException` |
| **Page Object Model** | **T11** | **`6.1`, `6.2`, `6.3`, `6.4`** | **`tuan-11/tests/test_pom_swaglabs.py`** | **14** | Gom toàn bộ 6 cụm vào `locators.py`, `elements.py`, `pages/*`, `conftest.py` (42/42 PASSED) |

## 7. Xuất lại Slide PDF và Báo cáo cuối PDF (khi cần chỉnh sửa)

Các file `tuan-06/slides.html`, `tuan-11/slides.html` và `tuan-11/bao_cao_cuoi.html` là bản nguồn HTML. Sau khi chỉnh sửa, xuất lại PDF bằng Microsoft Edge chế độ headless:

```powershell
# Xuất lại slide tuần 11 (khổ ngang 16:9)
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf="$PWD\tuan-11\slides.pdf" "file:///$($PWD.Path.Replace('\','/'))/tuan-11/slides.html"

# Xuất lại báo cáo cuối học phần (khổ A4 đứng, 6 trang)
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf="$PWD\bao_cao_cuoi.pdf" "file:///$($PWD.Path.Replace('\','/'))/tuan-11/bao_cao_cuoi.html"
```

## 8. Lỗi thường gặp & cách xử lý

| Lỗi | Nguyên nhân / cách sửa |
|---|---|
| `Connection refused` tới cổng 4723 | Chưa chạy `appium` ở terminal khác, hoặc Appium server đã dừng |
| `device offline` trên thiết bị khác (vd `127.0.0.1:16384`) | Trên máy có nhiều emulator; dùng `options.udid = "emulator-5554"` để ghim đúng thiết bị |
| Emulator treo / crash khi chạy lâu | Khởi động AVD với GPU phần mềm `-gpu swiftshader_indirect` và `-no-boot-anim` |
| `App not installed` | Chưa `adb install` file `.apk`, hoặc sai `appPackage` |
| `UiAutomator2 driver not installed` | Chạy `appium driver install uiautomator2` |
| `InvalidElementStateException` khi xoay ngang | `MainActivity` của Swag Labs khóa `SCREEN_ORIENTATION_PORTRAIT`; `test_orientation.py` và `tuan-11` đã xử lý tự động qua `wm set-ignore-orientation-request` và khôi phục sạch ở teardown |
| `pytest: command not found` | Chưa kích hoạt `.venv` (`.venv\Scripts\Activate.ps1`) hoặc chưa `pip install -r requirements.txt` |

## 9. Tài liệu & Ghi chú theo tuần

- Tuần 4: [`tuan-04/notes.md`](tuan-04/notes.md)
- Tuần 5: [`tuan-05/testcases.md`](tuan-05/testcases.md) · [`tuan-05/notes.md`](tuan-05/notes.md)
- Tuần 6: [`tuan-06/testcases.md`](tuan-06/testcases.md) · [`tuan-06/notes.md`](tuan-06/notes.md) · [`tuan-06/slides.pdf`](tuan-06/slides.pdf)
- Tuần 7: [`tuan-07/testcases.md`](tuan-07/testcases.md) · [`tuan-07/notes.md`](tuan-07/notes.md) · [`tuan-07/report.html`](tuan-07/report.html) · [`tuan-07/slides.pdf`](tuan-07/slides.pdf)
- Tuần 8: [`tuan-08/testcases.md`](tuan-08/testcases.md) · [`tuan-08/notes.md`](tuan-08/notes.md) · [`tuan-08/report.html`](tuan-08/report.html)
- Tuần 9: [`tuan-09/testcases.md`](tuan-09/testcases.md) · [`tuan-09/run_log.md`](tuan-09/run_log.md) · [`tuan-09/video.md`](tuan-09/video.md) · [`tuan-09/notes.md`](tuan-09/notes.md)
- Tuần 10: [`tuan-10/testcases.md`](tuan-10/testcases.md) · [`tuan-10/notes.md`](tuan-10/notes.md)
- Tuần 11 & Cuối môn: [`tuan-11/notes.md`](tuan-11/notes.md) · [`tuan-11/run_log.md`](tuan-11/run_log.md) · [`tuan-11/report.html`](tuan-11/report.html) · [`tuan-11/slides.pdf`](tuan-11/slides.pdf) · [`bao_cao_cuoi.pdf`](bao_cao_cuoi.pdf) · [`tong_ket.md`](tong_ket.md)
