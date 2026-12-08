# Tổng kết học phần Thực hành Kiểm thử Tự động (Tuần 4 – Tuần 11) – Nhóm App 1 (Team A1)

## 1. Tổng kết chung của nhóm A1

### Ba điều quan trọng nhất nhóm đã học được
1. **Hiểu kiến trúc và luồng thực thi trước khi viết test:** Nắm vững đường đi một lệnh `Python client → Appium Server (4723) → UiAutomator2 Driver → ADB/instrumentation → Android + Swag Labs` giúp nhóm khoanh vùng nhanh lỗi môi trường (`Connection refused`, chọn nhầm thiết bị khi thiếu `udid`, emulator GPU crash) tách biệt hoàn toàn với lỗi logic kiểm thử.
2. **Viết test ổn định bằng Locator tốt, Explicit Wait và xử lý ngoại lệ:** Ưu tiên `AppiumBy.ACCESSIBILITY_ID`, không dùng `time.sleep()`, tách bạch `implicitly_wait(0)` khỏi `WebDriverWait`, kiểm chứng chủ động ngoại lệ (`TimeoutException`, `StaleElementReferenceException`, `NoAlertPresentException`, `InvalidElementStateException`) và luôn dọn trạng thái sạch giữa các bài test.
3. **Tổ chức mã nguồn bền vững theo Page Object Model (POM) & `pytest fixture`:** Tách rời `locators.py`, `elements.py` (descriptor), `BasePage` và các lớp trang (`LoginPage`, `ProductsPage`, `ProductDetailPage`, `DrawingPage`, `CartPage`) kết hợp fixture dùng chung phiên Appium giúp bộ kiểm thử 14 ca chạy nhanh hơn rõ rệt, dễ đọc và khi giao diện đổi chỉ cần sửa đúng một chỗ.

### Một điều nhóm vẫn thấy còn khó
- **Kiểm soát tính ổn định của môi trường máy ảo Android khi chạy bộ test dài:** Máy ảo Android trên Windows tốn nhiều RAM/CPU, đôi khi bị treo hoặc văng khi dùng GPU host, đồng thời mỗi phiên bản Android (API 33/34/35) lại khác nhau về quyền `pm clear`, hộp thoại cấp quyền bộ nhớ hay cờ khóa xoay `SCREEN_ORIENTATION_PORTRAIT`.

### Một điều nhóm muốn tìm hiểu thêm
- **Tích hợp kiểm thử tự động vào CI/CD (GitHub Actions) & chạy song song trên nhiều thiết bị:** Tự động kích hoạt bộ test mỗi lần đẩy code / tạo Pull Request (dùng Android Emulator runner hoặc device farm như Sauce Labs / BrowserStack) kèm gửi báo cáo HTML và ảnh lỗi tự động.

---

## 2. Chia sẻ riêng của từng thành viên

### A48546 (Trưởng nhóm – ktphu1612)
- **3 điều học được:**
  1. Cách xây dựng quy trình Git theo từng nhánh tuần (`week-04` → `week-11`) và rà soát PR/merge về `main` sạch sẽ, không để sót file của thành viên.
  2. Cách đọc cây giao diện thật (XML `page_source` / Appium Inspector) thay vì đoán — nhờ vậy phát hiện nhanh khung lỗi là `ViewGroup`, canvas vẽ nằm trong `WebView`, và Swag Labs bị reset Activity khi ép xoay ngang.
  3. Thiết kế kiến trúc Page Object Model (`locators.py` + `BasePage` + `conftest.py` session fixture) giúp bộ kiểm thử chạy ổn định 3 lần liên tiếp.
- **1 điều còn khó:** Cân bằng thời gian chạy khi mỗi ca test cần đảm bảo độc lập trạng thái nhưng vẫn đủ nhanh để demo trực tiếp dưới 12 phút.
- **1 điều muốn tìm hiểu thêm:** Thiết lập GitHub Actions kết hợp Appium + Allure Report và chụp ảnh tự động qua pytest hook `pytest_runtest_makereport` khi có ca FAIL.

### A48942
- **3 điều học được:**
  1. Quy trình viết test case bằng lời (`testcases.md`) trước khi lập trình giúp xác định rõ tiền điều kiện, dữ liệu sai/biên và kết quả mong đợi.
  2. Cách tra cứu và áp dụng chính xác tài liệu `selenium-python` (Waits `5.1`/`5.2`, XPath `4.3`, Page Objects `6.1`–`6.4`, Locators `7.5`).
  3. Xuất báo cáo HTML tự chứa bằng `pytest-html --self-contained-html` để người không chạy code vẫn xem được đầy đủ kết quả.
- **1 điều còn khó:** Viết XPath tương đối ngắn gọn và bền vững cho các cấu trúc lồng nhau nhiều tầng trên Android (như từng dòng `test-Item` trong `YOUR CART`).
- **1 điều muốn tìm hiểu thêm:** Kỹ thuật Data-Driven Testing (`@pytest.mark.parametrize`) đọc bộ dữ liệu kiểm thử từ file CSV/JSON để mở rộng nhanh số ca kiểm thử biên.

### A48268 (Đinh Văn Thanh)
- **3 điều học được:**
  1. Cách thao tác với các cử chỉ di động chuẩn W3C và UiAutomator2 (`mobile: scrollGesture`, `mobile: dragGesture`, `ActionBuilder` + `PointerInput`).
  2. Cách xử lý hộp thoại hệ thống Android và popup xác nhận thông qua `driver.switch_to.alert` và `EC.alert_is_present()`.
  3. Tầm quan trọng của việc ghi chép nhật ký chạy lặp (`run_log.md`) và phân tích nguyên nhân gốc mỗi khi test bị chập chờn.
- **1 điều còn khó:** Phân biệt nhanh giữa `StaleElementReferenceException` do chuyển màn hình với lỗi locator khi ứng dụng React Native vẽ lại danh sách.
- **1 điều muốn tìm hiểu thêm:** Kiểm thử tự động với ứng dụng hybrid có nhiều ngữ cảnh (`NATIVE_APP` ↔ `WEBVIEW`) và kiểm thử trên thiết bị Android thật kết nối không dây (ADB over Wi-Fi).

### A49047 (Lê Văn Việt)
- **3 điều học được:**
  1. Xử lý khác biệt môi trường giữa Linux/Windows và Android 14/15 (`no_reset = True`, `options.udid`, `force_app_launch = True`, `terminate_app`/`activate_app`).
  2. Kiểm thử tương tác cấp thiết bị như xoay màn hình `PORTRAIT`/`LANDSCAPE`, ẩn bàn phím ảo `hide_keyboard()`, đối chiếu hình học `size`/`location` và so sánh ảnh chụp phần tử.
  3. Biết cách dùng AI có kiểm chứng: AI gợi ý khung code nhanh, nhưng luôn phải đối chiếu tài liệu chính thức và chạy thật trên máy ảo để sửa các điểm chưa sát thực tế.
- **1 điều còn khó:** Xử lý sự khác nhau về độ phân giải và bố cục (letterbox khi xoay ngang) giữa các dòng máy ảo Android khác nhau.
- **1 điều muốn tìm hiểu thêm:** Chạy song song cùng một bộ Page Object trên nhiều máy ảo Android bằng `pytest-xdist` và Appium Grid.
