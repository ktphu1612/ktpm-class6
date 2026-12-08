# Ghi chú tuần 11 – Tổ chức lại toàn bộ code theo Page Object & Trình bày vòng 2 (Nhóm A1)

## 1. Mục tiêu và công việc đã làm

- Tái cấu trúc (refactor) toàn bộ 6 cụm chức năng của nhóm A1 (**Đăng nhập + Sắp xếp + Chi tiết sản phẩm + Màn DRAWING + Giỏ hàng YOUR CART + Xoay màn hình**) theo chuẩn **Page Object Model** (mục `6.1`–`6.4` tài liệu `selenium-python`):
  - `tuan-11/locators.py` (`6.4 Locators`): gom toàn bộ locator của 6 màn hình vào 1 file duy nhất (`LoginLocators`, `MenuLocators`, `ProductsLocators`, `ProductDetailLocators`, `DrawingLocators`, `CartLocators`).
  - `tuan-11/elements.py` (`6.3 Page elements`): lớp descriptor `BasePageElement` (`__set__` / `__get__`) dùng cho `LoginPage.username` và `LoginPage.password`.
  - `tuan-11/pages/` (`6.2 Page object classes`): `BasePage`, `LoginPage`, `ProductsPage`, `ProductDetailPage`, `DrawingPage`, `CartPage`.
  - `tuan-11/conftest.py`: `pytest fixture` quản lý phiên Appium (`driver` scope `session`) và dọn trạng thái sạch (`app_sach` scope `function`).
  - `tuan-11/tests/test_pom_swaglabs.py` (`6.1 Test case`): 14 ca kiểm thử sạch sẽ, đọc như kịch bản nghiệp vụ, không lặp lại locator hay lệnh wait thô.
- Chạy kiểm chứng ổn định **3 lần liên tiếp** đạt **42/42 PASSED (14/14 × 3)** và xuất báo cáo `tuan-11/report.html` + `tuan-11/run_log.md`.
- Hoàn thiện bộ slide vòng 2 (`tuan-11/slides.pdf` / `slides.pptx`, 10 trang), báo cáo cuối ngắn (`bao_cao_cuoi.pdf`, 6 trang) và tổng kết (`tong_ket.md`).

## 2. Trả lời câu hỏi phần đọc

### Câu 1 (UiAutomator2 – Mobile gestures): Nếu danh sách dài hơn màn hình, bài kiểm thử của team xử lý thế nào?
- Nhóm dùng 2 kỹ thuật kết hợp trong `BasePage` và `ProductsPage`:
  1. `driver.execute_script("mobile: scrollGesture", {...})` để cuộn xuống theo vùng tọa độ tương đối (dùng trên màn Chi tiết sản phẩm tìm nút `test-ADD TO CART` và trên `YOUR CART` tìm `test-CONTINUE SHOPPING`).
  2. `AppiumBy.ANDROID_UIAUTOMATOR` với `new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView(new UiSelector().text("..."))` để tự cuộn tới đúng sản phẩm nằm ngoài khung nhìn (cả màn dọc lẫn màn ngang `LANDSCAPE`).

### Câu 2 (GitHub Actions – Quickstart): Làm thế nào để bài kiểm thử tự chạy mỗi lần team đẩy code?
- Tạo file workflow `.github/workflows/tests.yml` với trigger `on: [push, pull_request]`.
- Trong job chạy trên runner (ví dụ `macos-latest` hoặc `ubuntu-latest` có KVM), khai báo các bước: `actions/checkout`, cài Python + `pip install -r requirements.txt`, cài Node/Appium + driver `uiautomator2`, khởi động Android Emulator (qua action `reactivecircus/android-emulator-runner`), cài file `.apk` Swag Labs, chạy `pytest tuan-11/tests --html=report.html --self-contained-html` và upload `report.html` làm artifact qua `actions/upload-artifact`.

### Câu 3 (Page Object Models): Nếu ứng dụng đổi accessibility id của một phần tử, team cần sửa những chỗ nào?
- Chỉ cần sửa **duy nhất 1 dòng** trong `tuan-11/locators.py`. Toàn bộ các lớp Page Object trong `tuan-11/pages/` và 14 test case trong `tuan-11/tests/test_pom_swaglabs.py` không cần chỉnh sửa gì thêm.

## 3. Ghi chú theo từng thành viên

- **A48546 (Trưởng nhóm – ktphu1612):** Thiết kế kiến trúc `tuan-11/` (`locators.py`, `elements.py`, `BasePage`, `conftest.py`), chạy kiểm chứng ổn định 3 lần liên tiếp 42/42 PASSED và tổng hợp `bao_cao_cuoi.pdf`.
- **A48942:** Viết và rà soát `LoginPage`, `ProductsPage`, `CartPage`, kiểm tra `tuan-11/report.html` và biên tập nội dung slide vòng 2.
- **A48268 (Đinh Văn Thanh):** Viết và rà soát `ProductDetailPage`, `DrawingPage`, tổng hợp bảng đối chiếu 3 lần chạy trong `tuan-11/run_log.md`.
- **A49047 (Lê Văn Việt):** Hoàn thiện fixture dọn trạng thái (`app_sach` + reset xoay `PORTRAIT`), kiểm tra tương thích `pytest --collect-only` toàn repo (35 bài) và biên soạn phần tổng kết `tong_ket.md`.

## 4. Ghi chú về việc dùng AI

- Nhóm tham khảo AI cách triển khai Python Descriptor chuẩn mục `6.3 Page elements` (`__set__`/`__get__`) và thiết kế fixture `scope="session"` kết hợp `scope="function"` trong `pytest`.
- Toàn bộ 14 bài POM đã được chạy kiểm chứng thật 3 lần liên tiếp (42/42 PASSED) và xuất báo cáo `tuan-11/report.html` thật trên máy ảo `Pixel_7`.
