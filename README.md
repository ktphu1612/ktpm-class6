# KTPM – Nhóm App (Appium + Swag Labs)

Repo bài thực hành kiểm thử tự động trên ứng dụng **Swag Labs** (Android),
dùng **Appium + UiAutomator2**, viết bằng **Python + pytest**.

## Tiến độ

| Tuần | Nội dung | Trạng thái |
|---|---|---|
| 4 | Cài môi trường và chạy smoke test đầu tiên (đủ 4 thành viên) | Hoàn thành |
| 5 | 3 test case cho chức năng Đăng nhập | Hoàn thành, 3/3 PASSED |
| 6 | Chuyên đề Waits / Locators / Exceptions (`5.1`, `5.2`, `7.5`, `7.1`), Chức năng 1: Sắp xếp sản phẩm & Slide vòng 1 | Hoàn thành, 4/4 PASSED |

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
├─ requirements.txt          # thư viện Python cần cài
├─ tuan-04/
│  ├─ test_smoke.py          # smoke test: mở app, kiểm tra ô đăng nhập
│  ├─ notes.md               # ghi chú tuần 4
│  └─ anh/                   # ảnh chụp màn hình chạy thành công
├─ tuan-05/
│  ├─ test_login.py          # 3 test case Đăng nhập
│  ├─ testcases.md           # mô tả 3 test case bằng lời
│  ├─ notes.md               # ghi chú tuần 5 (mỗi thành viên tự viết)
│  └─ anh/                   # ảnh kết quả chạy 3 test case
├─ tuan-06/
│  ├─ test_sort_products.py  # 4 test case Sắp xếp sản phẩm (5.1, 5.2, 7.5, 7.1)
│  ├─ testcases.md           # mô tả 4 test case Sắp xếp bằng lời
│  ├─ anh/                   # ảnh màn hình sắp xếp & kết quả pytest 4/4 PASSED
│  ├─ slides.pdf             # slide trình bày tuần 6 (8 trang, bản nộp chính)
│  ├─ slides.pptx            # bản trình chiếu PowerPoint (8 trang)
│  ├─ slides.html            # bản nguồn HTML để chỉnh sửa slide
│  └─ notes.md               # ghi chú tuần 6: chuyên đề, góp ý, kế hoạch cải thiện
└─ README.md
```

## 3. Cài đặt môi trường

### 3.1. Phần mềm bắt buộc

| Phần mềm | Phiên bản | Kiểm tra |
|---|---|---|
| Node.js | 18 trở lên | `node -v` |
| JDK | 17 | `java -version` |
| Android Studio | mới nhất | có `adb` trong `platform-tools` |
| Python | 3.10 trở lên | `python --version` |
| Appium | 2 trở lên | `appium --version` |

Thêm biến môi trường (Windows):

- `JAVA_HOME` → thư mục cài JDK 17
- `ANDROID_HOME` → `%LOCALAPPDATA%\Android\Sdk` (hoặc đường dẫn SDK thực tế)
- Thêm vào `PATH`: `%ANDROID_HOME%\platform-tools` và `%ANDROID_HOME%\emulator`

Mở terminal mới rồi kiểm tra:

```powershell
java -version
adb devices
```

### 3.2. Tạo máy ảo Android (AVD)

Android Studio → **Device Manager** → **Create Virtual Device** → chọn Pixel 5
(hoặc tương tự) → hệ điều hành **API 33+** → Finish → bấm ▶ để khởi động.

Máy yếu có thể dùng điện thoại Android thật: bật **USB debugging**, cắm cáp,
rồi dùng `adb devices` để lấy mã thiết bị.

> Nên dùng **Cold boot** khi máy ảo chạy chập chờn. Nếu emulator hay treo,
> thử chạy với GPU phần mềm: `-gpu swiftshader_indirect` và tăng RAM cho AVD.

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
adb install -r "đường-dẫn\Android.SauceLabs.Mobile.Sample.app.2.7.1.apk"
```

Hoặc kéo thả trực tiếp file `.apk` vào giao diện máy ảo.

Kiểm tra app đã cài:

```powershell
adb shell pm list packages | findstr swaglabs
```

### 3.5. Cài thư viện Python

Tại thư mục gốc của repo:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 4. Cấu hình thiết bị

Chạy lệnh sau để lấy tên thiết bị:

```powershell
adb devices
```

Ví dụ:

```text
emulator-5554    device
```

Mở các file sau và sửa `DEVICE_NAME` cho đúng với máy của bạn:

- `tuan-04/test_smoke.py`
- `tuan-05/test_login.py`
- `tuan-06/test_sort_products.py`

```python
APPIUM_SERVER = "http://127.0.0.1:4723"
DEVICE_NAME = "emulator-5554"
```

Nếu dùng điện thoại thật, `DEVICE_NAME` là mã máy hiện trong `adb devices`,
ví dụ `R58M123ABCD`.

## 5. Chạy bài kiểm thử

### 5.1. Khởi động Appium server

Mở **một terminal riêng** và giữ nguyên terminal này:

```powershell
appium
```

Nếu Appium báo thiếu driver:

```powershell
appium driver install uiautomator2
```

### 5.2. Chạy smoke test tuần 4

Tại thư mục gốc của repo:

```powershell
python tuan-04/test_smoke.py
```

Hoặc chạy bằng pytest:

```powershell
pytest tuan-04/test_smoke.py -v
```

Kết quả mong đợi:

```text
1. Đang kết nối Appium và mở ứng dụng Swag Labs...
2. Chờ màn hình đăng nhập hiện ra...
3. Đã thấy ô nhập tên đăng nhập, kiểm tra...
KẾT QUẢ: PASSED - ứng dụng mở được và có ô nhập tên đăng nhập
4. Đã đóng ứng dụng.
```

### 5.3. Chạy 3 test case Đăng nhập tuần 5

```powershell
pytest tuan-05/test_login.py -v
```

Kết quả mong đợi:

```text
tuan-05/test_login.py::test_dang_nhap_dung_vao_duoc_manh_products PASSED
tuan-05/test_login.py::test_dang_nhap_tai_khoan_bi_khoa           PASSED
tuan-05/test_login.py::test_dang_nhap_bi_trong_mat_khau           PASSED

3 passed
```

Chi tiết 3 test case nằm trong `tuan-05/testcases.md`.

> Nên chạy bằng `pytest` thay vì `python tuan-05/test_login.py`.
> Khi chạy trực tiếp bằng Python, nếu bài đầu lỗi thì các bài sau sẽ không chạy
> và không có bảng tổng kết 3 bài.

### 5.4. Chạy 4 test case Sắp xếp sản phẩm tuần 6

```powershell
pytest tuan-06/test_sort_products.py -v
```

Kết quả mong đợi:

```text
tuan-06/test_sort_products.py::test_sap_xep_gia_thap_den_cao PASSED
tuan-06/test_sort_products.py::test_sap_xep_ten_z_den_a PASSED
tuan-06/test_sort_products.py::test_sap_xep_gia_cao_den_thap_voi_implicit_wait PASSED
tuan-06/test_sort_products.py::test_tieu_chi_sap_xep_khong_ton_tai_nem_timeout_va_huy PASSED

4 passed
```

### 5.5. Chạy toàn bộ bài kiểm thử

```powershell
pytest -v
```

Lệnh này chạy toàn bộ 8 bài kiểm thử: 1 smoke test tuần 4, 3 test case Đăng nhập tuần 5 và 4 test case Sắp xếp sản phẩm tuần 6.

## 6. Nội dung kiểm thử tuần 5

| ID | Test case | Dữ liệu | Kết quả mong đợi | Hàm kiểm thử |
|---|---|---|---|---|
| TC-LOGIN-01 | Đăng nhập thành công | `standard_user` / `secret_sauce` | Vào màn hình PRODUCTS | `test_dang_nhap_dung_vao_duoc_manh_products` |
| TC-LOGIN-02 | Tài khoản bị khoá | `locked_out_user` / `secret_sauce` | Hiện `Sorry, this user has been locked out.` | `test_dang_nhap_tai_khoan_bi_khoa` |
| TC-LOGIN-03 | Bỏ trống mật khẩu | `standard_user` / *(trống)* | Hiện `Password is required` | `test_dang_nhap_bi_trong_mat_khau` |

Ảnh kết quả chạy nằm trong `tuan-05/anh/`:

- `01_dang_nhap_dung_vao_manh_PRODUCTS.png`
- `02_tai_khoan_bi_khoa.png`
- `03_bo_trong_mat_khau.png`
- `04_ket_qua_pytest_3_passed.png`

Kết quả đã kiểm chứng: **3/3 PASSED** trên emulator Android.

## 7. Nội dung tuần 6 – Chuyên đề tài liệu & Chức năng 1: Sắp xếp sản phẩm

Theo phân công tuần 6 cho **Nhóm A1** (`Phan_cong_GitHub_T6-T11_v3.xlsx`), nội dung gồm chuyên đề tài liệu `selenium-python` (**5.1 Explicit Waits**, **5.2 Implicit Waits**, **7.5 Locate elements By**, **7.1 Exceptions**), kiến trúc Appium và 4 test case cho màn hình `PRODUCTS`:

| ID | Test case | Tiêu chí / Dữ liệu | Kết quả mong đợi | Hàm kiểm thử |
|---|---|---|---|---|
| TC-SORT-01 | Giá thấp đến cao | `Price (low to high)` | Đầu tiên là `Sauce Labs Onesie` (`$7.99`), giá tăng dần | `test_sap_xep_gia_thap_den_cao` |
| TC-SORT-02 | Tên Z đến A | `Name (Z to A)` | Đầu tiên là `Test.allTheThings() T-Shirt (Red)`, tên giảm dần | `test_sap_xep_ten_z_den_a` |
| TC-SORT-03 | Giá cao đến thấp (`implicitly_wait`) | `Price (high to low)` | Đầu tiên là `Sauce Labs Fleece Jacket` (`$49.99`), reset `implicitly_wait(0)` | `test_sap_xep_gia_cao_den_thap_voi_implicit_wait` |
| TC-SORT-04 | Tiêu chí sai & hủy (`TimeoutException`) | `Price (invalid)` → `Cancel` | Ném `TimeoutException`, bấm `Cancel` giữ nguyên thứ tự | `test_tieu_chi_sap_xep_khong_ton_tai_nem_timeout_va_huy` |

Kết quả đã kiểm chứng: **4/4 PASSED** (66.07s) trên emulator `Pixel_7`. Ảnh minh chứng nằm trong `tuan-06/anh/`.

Bộ slide trình bày tuần 6 (8 trang) nằm trong `tuan-06/`:

- `slides.pdf` – bản nộp chính: kiến trúc Appium tự vẽ, chuyên đề `5.1`, `5.2`, `7.5`, `7.1`, demo 4 test case Sắp xếp sản phẩm và ảnh chạy thật.
- `slides.pptx` – bản PowerPoint tương ứng để trình chiếu.
- `slides.html` – bản nguồn để chỉnh sửa nội dung.
- `notes.md` – ghi chú tuần 6: trả lời câu hỏi phần đọc, góp ý nhận được và điều nhóm cải thiện.

Sau khi sửa `slides.html`, xuất lại PDF bằng Edge hoặc Chrome:

```powershell
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf="$PWD\tuan-06\slides.pdf" "file:///$($PWD.Path.Replace('\','/'))/tuan-06/slides.html"
```

Hoặc mở `slides.html` bằng trình duyệt rồi **Ctrl+P → Save as PDF** (khổ ngang, tắt header/footer).

## 8. Lỗi thường gặp

| Lỗi | Nguyên nhân / cách sửa |
|---|---|
| `Connection refused` tới cổng 4723 | Chưa chạy `appium` ở terminal khác, hoặc Appium server đã dừng |
| `No device found` / `deviceName` sai | Chưa mở máy ảo, hoặc `adb devices` không thấy thiết bị |
| `Could not find a connected Android device` | Emulator bị tắt/treo giữa chừng; kiểm tra `adb devices`, khởi động lại emulator bằng Cold boot |
| Emulator treo, đứng hình | Thử Cold boot, dùng GPU phần mềm (`-gpu swiftshader_indirect`), tăng RAM cho AVD; không tắt emulator khi đang chạy test |
| `App not installed` | Chưa `adb install` file `.apk`, hoặc sai `appPackage` |
| `UiAutomator2 driver not installed` | Chạy `appium driver install uiautomator2` |
| `JAVA_HOME is not set` | Cài JDK 17 và đặt biến `JAVA_HOME`, mở lại terminal |
| `Element not found` quá 60 giây | App chưa load xong, hoặc accessibility id đã đổi → kiểm tra bằng Appium Inspector |
| `pytest: command not found` | Chưa kích hoạt `.venv` hoặc chưa `pip install -r requirements.txt` |

## 9. Ghi chú

- Ghi chú tuần 4: `tuan-04/notes.md`
- Ghi chú tuần 5: `tuan-05/notes.md`
- Ghi chú tuần 6: `tuan-06/notes.md`; slide: `tuan-06/slides.pdf` (`slides.pptx`, `slides.html`)
- Tuần 7: chức năng 2 của nhóm A1 – **Chi tiết sản phẩm & quay lại** (nộp trong `tuan-07/` trên nhánh `week-07`).
- Khi gặp lỗi, ghi lại lỗi và cách sửa để đưa vào phần ghi chú tuần.
