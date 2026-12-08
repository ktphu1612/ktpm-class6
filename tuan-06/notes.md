# Ghi chú tuần 6 – Báo cáo chuyên đề tài liệu & Chức năng 1: Sắp xếp sản phẩm (Nhóm A1)

## 1. Mục tiêu và công việc đã làm

- Thực hiện đúng phân công tuần 6 của **Nhóm A1** theo `Phan_cong_GitHub_T6-T11_v3.xlsx` kết hợp yêu cầu trình bày vòng 1 của `Timeline_Auto_Test_T4-T11_v5.xlsx`:
  - **Chuyên đề tài liệu `selenium-python`:** `5.1 Explicit Waits`, `5.2 Implicit Waits`, `7.5 Locate elements By`, `7.1 Exceptions`.
  - **Kiến trúc Appium:** vẽ sơ đồ đường đi lệnh từ `Python client → Appium Server → UiAutomator2 Driver → ADB/instrumentation → Android + Swag Labs`.
  - **Chức năng 1 – Sắp xếp sản phẩm (`PRODUCTS`):** viết tài liệu test case (`tuan-06/testcases.md`) và 4 bài kiểm thử tự động (`tuan-06/test_sort_products.py`) sử dụng đầy đủ 8 hàm bắt buộc: `webdriver.Remote`, `AppiumBy.ACCESSIBILITY_ID`, `WebDriverWait`, `EC.visibility_of_element_located`, `EC.element_to_be_clickable`, `implicitly_wait`, `find_elements`, `TimeoutException`.
- Chạy kiểm chứng trực tiếp trên emulator `Pixel_7` (`emulator-5554`) với Appium server `3.8.0`: đạt **4/4 PASSED trong 66.07 giây**, lưu đầy đủ ảnh màn hình và kết quả `pytest` vào `tuan-06/anh/`.
- Hoàn thiện bộ slide 8 trang: `tuan-06/slides.html` (nguồn), `tuan-06/slides.pdf` (bản nộp chính) và `tuan-06/slides.pptx` (bản trình chiếu PowerPoint).

## 2. Trả lời câu hỏi phần đọc & tổng hợp chuyên đề

### Câu 1: WebDriver khác Selenium IDE và Selenium Grid ở đâu?

| Thành phần | Bản chất | Dùng khi nào |
|---|---|---|
| **Selenium IDE** | Công cụ ghi và phát lại thao tác trên trình duyệt, không cần viết code. | Học thử, kiểm tra nhanh một luồng; khó bảo trì lâu dài. |
| **WebDriver** | Thư viện/API cho phép viết code điều khiển trình duyệt (hoặc ứng dụng qua Appium), chạy ổn định và tích hợp với `pytest`, CI. | Xây dựng bộ kiểm thử tự động thực sự, dễ tái sử dụng và bảo trì. |
| **Selenium Grid** | Hạ tầng chạy phân tán trên nhiều máy/trình duyệt song song. | Bộ test lớn, cần rút ngắn thời gian chạy trên nhiều môi trường. |

### Câu 2: Đường đi của một lệnh Appium (từ code tới thiết bị Android)

```text
Code Python (client: webdriver.Remote, WebDriverWait)
        │  lệnh W3C qua HTTP
        ▼
Appium Server (Node.js, http://127.0.0.1:4723)
        │  định tuyến theo sessionId
        ▼
UiAutomator2 Driver (trên máy tính)
        │  ADB / instrumentation
        ▼
Thiết bị Android (Pixel_7 / emulator-5554) + Swag Labs
```

Chiều ngược lại, thiết bị trả về element id, thuộc tính `text`, trạng thái hiển thị hoặc ngoại lệ (`NoSuchElementException`, `StaleElementReferenceException`…). Hiểu rõ từng tầng giúp phân loại lỗi nhanh trước khi sửa code.

### Câu 3: Vì sao kiểm thử giao diện (UI) nên ít và có chọn lọc?

- UI test chạy **chậm** (phải khởi động app/emulator), dễ bị **flaky** do tốc độ render và **tốn công bảo trì** khi giao diện thay đổi.
- Theo **Test Pyramid** (Martin Fowler), nên tập trung số lượng lớn cho Unit/Integration test và chỉ chọn các luồng nghiệp vụ quan trọng nhất cho UI test.

### Câu 4 (Chuyên đề `5.1` & `5.2`): Explicit Waits khác Implicit Waits ở điểm nào?

- **Explicit Wait (`5.1`):** Dùng `WebDriverWait(driver, timeout).until(condition)` để chờ **một điều kiện cụ thể** (như `EC.visibility_of_element_located`, `EC.element_to_be_clickable`, `EC.invisibility_of_element_located`) ngay tại bước cần chờ.
- **Implicit Wait (`5.2`):** Dùng `driver.implicitly_wait(seconds)` để áp dụng thời gian chờ toàn cục mỗi khi gọi `find_element` / `find_elements`. Chỉ chờ phần tử **tồn tại**, không chờ hiển thị hay bấm được.
- **Quy tắc quan trọng:** Không trộn lẫn `implicitly_wait > 0` với `WebDriverWait`. Trong `TC-SORT-03`, nhóm đặt `driver.implicitly_wait(5)` để minh họa mục `5.2`, sau đó đặt ngay `driver.implicitly_wait(0)` trước khi gọi `WebDriverWait`.

### Câu 5 (Chuyên đề `7.5` & `7.1`): `find_elements` và `TimeoutException` được dùng ra sao trong bài Sắp xếp?

- `find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item title")` và `find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Price")` trả về toàn bộ danh sách tên và giá sản phẩm đang hiển thị (không ném lỗi nếu rỗng), từ đó nhóm so sánh trực tiếp thứ tự bằng `sorted(...)`.
- Khi chờ một tiêu chí sắp xếp không tồn tại (`"Price (invalid)"`) trong `TC-SORT-04`, `WebDriverWait(driver, 3)` ném đúng `TimeoutException`, được xác nhận bằng `pytest.raises(TimeoutException)` rồi bấm `Cancel` để giữ nguyên danh sách cũ.

## 3. Góp ý nhận được ở vòng trình bày tuần 6

1. **Nhầm nội dung trình bày ở phiên đầu:** Nhóm ban đầu chỉ bám theo bản `Timeline v5` cũ (trình bày lại Đăng nhập của tuần 5) nên bị thiếu chuyên đề tài liệu (`5.1`, `5.2`, `7.5`, `7.1`) và chưa có demo Chức năng 1 (*Sắp xếp sản phẩm*) theo bảng phân công mới `Phan_cong_GitHub_T6-T11_v3.xlsx`.
2. **Quản lý file và nhánh GitHub chưa gọn:** Nhánh `week-04`, `week-05`, `week-06` và `main` có lúc đẩy trực tiếp không qua luồng chuẩn (như thiếu ảnh `A48268_smoke.png` trên `main`, xóa mất `slides.pdf` nhưng chưa cập nhật `README.md`).
3. **Cần chủ động phát biểu và giải thích rõ từng dòng code:** Mọi thành viên phải nắm vững lý do chọn từng điều kiện `EC`, cách xử lý `TimeoutException` / `StaleElementReferenceException` và phân biệt lỗi môi trường với lỗi test.
4. **Cần có minh chứng ảnh chạy `pytest` rõ ràng:** Ngoài ảnh màn hình ứng dụng, cần lưu cả ảnh kết quả terminal `pytest` hiện rõ tổng số bài `PASSED`.

## 4. Điều nhóm đã và sẽ cải thiện

- **Đã sửa ngay ở tuần 6:**
  - Khôi phục đủ ảnh smoke test của cả 4 thành viên (`A48268`, `A48546`, `A48942`, `A49047`) và bổ sung ảnh terminal `pytest` cho tuần 5 & tuần 6.
  - Bổ sung đầy đủ code kiểm thử chức năng **Sắp xếp sản phẩm** (`tuan-06/test_sort_products.py`, 4/4 PASSED), `tuan-06/testcases.md` và cập nhật lại toàn bộ bộ slide (`slides.html`, `slides.pdf`, `slides.pptx`) đúng chuyên đề `5.1`, `5.2`, `7.5`, `7.1`.
- **Áp dụng cho các tuần tiếp theo (Tuần 7–11):**
  - Trước mỗi tuần luôn đối chiếu song song cả 2 tài liệu (`Phan_cong_GitHub_T6-T11_v3.xlsx` và `Timeline_Auto_Test_T4-T11_v5.xlsx`) để không sót chức năng hay hàm bắt buộc.
  - Thống nhất làm việc theo nhánh `week-<số tuần>`, kiểm tra chạy thật `pytest` đạt 100% rồi mới merge vào `main`.
  - Mọi thành viên đều tự chạy lại bộ test và luyện giải thích một phần code trước khi lên lớp.

## 5. Kết quả chạy kiểm thử tuần 6

Lệnh chạy:

```powershell
pytest tuan-06/test_sort_products.py -v
```

Kết quả thực tế trên emulator `Pixel_7` (`emulator-5554`):

```text
tuan-06/test_sort_products.py::test_sap_xep_gia_thap_den_cao PASSED                     [ 25%]
tuan-06/test_sort_products.py::test_sap_xep_ten_z_den_a PASSED                          [ 50%]
tuan-06/test_sort_products.py::test_sap_xep_gia_cao_den_thap_voi_implicit_wait PASSED   [ 75%]
tuan-06/test_sort_products.py::test_tieu_chi_sap_xep_khong_ton_tai_nem_timeout_va_huy PASSED [100%]

4 passed in 66.07s (0:01:06)
```

Ảnh minh chứng trong `tuan-06/anh/`:
- `01_sap_xep_gia_thap_den_cao.png`
- `02_sap_xep_ten_z_den_a.png`
- `03_sap_xep_gia_cao_den_thap.png`
- `04_hop_thoai_sap_xep.png`
- `05_ket_qua_pytest_4_passed.png`

## 6. Ghi chú theo từng thành viên

- **A48546 (Trưởng nhóm – ktphu1612):** Dọn sạch nhánh tuần 4–5, khảo sát cây giao diện thật của màn hình `PRODUCTS` và hộp thoại `Sort items by...`, viết bộ kiểm thử `tuan-06/test_sort_products.py` và chạy kiểm chứng 4/4 PASSED trên `Pixel_7`. Cập nhật bộ slide 8 trang đủ chuyên đề `5.1`, `5.2`, `7.5`, `7.1`.
- **A48942:** Đối chiếu các mục tài liệu `selenium-python` (`5.1 Explicit Waits`, `5.2 Implicit Waits`, `7.5 Locate elements By`, `7.1 Exceptions`) với code thực tế, biên soạn bảng so sánh `find_element` vs `find_elements` và rà soát `tuan-06/testcases.md`.
- **A48268 (Đinh Văn Thanh):** Kiểm tra lại sơ đồ kiến trúc Appium, rà soát các lỗi môi trường thường gặp theo từng tầng và đối chiếu kịch bản `TC-SORT-04` (`TimeoutException` + bấm `Cancel`).
- **A49047 (Lê Văn Việt):** Hỗ trợ kiểm thử tính độc lập giữa các ca kiểm thử khi dùng `no_reset = True` kết hợp `dang_xuat()` để mọi test case luôn bắt đầu từ danh sách mặc định `Name (A to Z)`.

## 7. Ghi chú về việc dùng AI

- Nhóm có dùng AI hỗ trợ đối chiếu các mục tài liệu `selenium-python` (`5.1`, `5.2`, `7.5`, `7.1`), gợi ý cấu trúc `test_sort_products.py` và bố cục slide HTML/PDF.
- Mọi locator (`test-Modal Selector Button`, `Selector container`, `test-Item title`, `test-Price`), thứ tự sản phẩm, kết quả `4 passed in 66.07s` và 5 ảnh minh chứng đều do nhóm tự kiểm tra và chạy trực tiếp trên ứng dụng Swag Labs thật.
- **Điểm AI dễ nhầm cần tự kiểm chứng:** Ở giao diện lưới 2 cột của Swag Labs, `find_elements` có thể trả về 4 `test-Item title` nhưng chỉ 2 `test-Price` kịp nằm trong màn hình; nhóm phát hiện ngay khi đọc cây UI thật nên tách kiểm tra tên và giá riêng rẽ thay vì ghép cặp mù quáng theo chỉ số.

## 8. Việc tiếp theo (chuẩn bị tuần 7 – nhánh `week-07`)

- **Chức năng 2 của nhóm A1:** **Chi tiết sản phẩm & quay lại** (`Swag Labs – chi tiết sản phẩm`).
- **Mục tài liệu `selenium-python`:** `3.6 History and location`, `5.1 Explicit Waits`, `7.19 Remote WebDriver`, `7.1 Exceptions`.
- **Hàm bắt buộc:** `click`, `text`, `back`, `WebDriverWait`, `mobile: scrollGesture`, `AppiumBy.ANDROID_UIAUTOMATOR`, `StaleElementReferenceException`.
- Kèm thí nghiệm so sánh **không dùng wait vs. có dùng `WebDriverWait`** và nộp trong `tuan-07/`.

## 9. Đường dẫn liên quan

- Kịch bản kiểm thử: `tuan-06/test_sort_products.py`
- Mô tả test case: `tuan-06/testcases.md`
- Ảnh minh chứng: `tuan-06/anh/`
- Slide trình bày: `tuan-06/slides.pdf` (nguồn HTML: `tuan-06/slides.html`, bản PowerPoint: `tuan-06/slides.pptx`)
