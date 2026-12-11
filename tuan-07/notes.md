# Ghi chú tuần 7 – Chờ đúng lúc (Waits) & Chức năng 2: Chi tiết sản phẩm & quay lại (Nhóm A1)

## 1. Mục tiêu và công việc đã làm

- Thực hiện thí nghiệm so sánh bài kiểm thử **không dùng lệnh chờ** và **có dùng `WebDriverWait`** sau khi bấm `LOGIN`.
- Hoàn thiện 4 bài kiểm thử cho **Chức năng 2: Chi tiết sản phẩm & quay lại** (`tuan-07/test_product_detail.py` và `tuan-07/testcases.md`), áp dụng đúng 4 mục tài liệu `selenium-python` (`3.6 History and location`, `5.1 Explicit Waits`, `7.19 Remote WebDriver`, `7.1 Exceptions`) và đủ 7 hàm bắt buộc (`click`, `text`, `back`, `WebDriverWait`, `mobile: scrollGesture`, `AppiumBy.ANDROID_UIAUTOMATOR`, `StaleElementReferenceException`).
- Không dùng `time.sleep`; toàn bộ chạy đạt **4/4 PASSED (83.36s)** trên emulator `Pixel_7`.

## 2. Kết quả thí nghiệm: Không dùng wait vs. Có dùng `WebDriverWait`

Nhóm chạy thử kịch bản: nhập `standard_user` / `secret_sauce`, bấm `test-LOGIN` rồi **gọi ngay** `driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS")` với `implicitly_wait(0)`:

- **Không dùng wait:** App chưa kịp chuyển màn hình, lệnh tìm phần tử thất bại ngay với ngoại lệ:
  ```text
  NoSuchElementException: Message: An element could not be located on the page using the given search parameters.
  ```
- **Sau khi thêm `WebDriverWait(driver, 30).until(EC.visibility_of_element_located(...))`:** Appium tự lặp kiểm tra cho đến khi màn `PRODUCTS` vẽ xong và trả về `displayed = True`, chạy ổn định 100%.
- **Nhận xét:** Bài kiểm thử giao diện bị chập chờn (flaky) chủ yếu do script chạy nhanh hơn tốc độ render màn hình của ứng dụng. `WebDriverWait` chỉ chờ đúng khoảng thời gian thực sự cần, nhanh và ổn định hơn nhiều so với chờ cứng.

## 3. Trả lời câu hỏi phần đọc

### Câu 1: Vì sao không nên dùng `time.sleep` để chờ?
- Nếu đặt thời gian ngủ quá ngắn, máy chậm sẽ vẫn lỗi `NoSuchElementException`.
- Nếu đặt quá dài (ví dụ `time.sleep(10)` ở mỗi bước), cả bộ test sẽ bị kéo dài lãng phí dù phần tử đã hiện sau 0.5 giây.
- `WebDriverWait` kiểm tra điều kiện liên tục và đi tiếp ngay khi phần tử sẵn sàng.

### Câu 2: Chờ “phần tử hiển thị” khác chờ “phần tử bấm được” thế nào?
- `EC.visibility_of_element_located`: kiểm tra phần tử tồn tại trong cây UI **và đang hiển thị** (có kích thước > 0) — phù hợp khi đọc `.text` như `test-Price`, `test-Description`.
- `EC.element_to_be_clickable`: ngoài việc hiển thị, phần tử còn phải ở trạng thái **enabled (có thể bấm)** — phù hợp cho nút `test-ADD TO CART`, `test-BACK TO PRODUCTS`, tiêu đề sản phẩm.

### Câu 3 (Team A1 – UiAutomator2 Mobile gestures): Khi nào phải cuộn thì mới thấy hết danh sách?
- Khi nội dung dài hơn chiều cao màn hình thiết bị (`ScrollView` / `RecyclerView`), Android chỉ dựng các view nằm trong khung nhìn (viewport).
- Trong Swag Labs: nút `test-ADD TO CART` ở màn Chi tiết sản phẩm bị khuất dưới ảnh lớn → phải cuộn bằng `driver.execute_script("mobile: scrollGesture", ...)` mới bấm được; tương tự sản phẩm cuối `Test.allTheThings() T-Shirt (Red)` ở màn `PRODUCTS` cần `UiScrollable(...).scrollIntoView(...)` qua `AppiumBy.ANDROID_UIAUTOMATOR`.

## 4. Điểm kỹ thuật đáng chú ý từ thực tế chạy

- Khi bấm từ `PRODUCTS` sang màn Chi tiết sản phẩm, React Navigation vẫn giữ màn `PRODUCTS` trong ngăn xếp nên phần tử cũ chưa bị hủy ngay. Ngược lại, khi gọi **`driver.back()`** để quay về `PRODUCTS`, màn Chi tiết bị tháo (unmount) khỏi ngăn xếp → tương tác lại tham chiếu `o_nut_quay_lai` (`test-BACK TO PRODUCTS`) lập tức ném **`StaleElementReferenceException`**. Nhóm đã dùng đúng phát hiện thực tế này trong `TC-DETAIL-04`.

## 5. Kết quả chạy kiểm thử tuần 7

```text
tuan-07/test_product_detail.py::test_mo_chi_tiet_doi_chieu_ten_gia_va_quay_lai PASSED [ 25%]
tuan-07/test_product_detail.py::test_cuon_chi_tiet_bang_scroll_gesture_va_them_vao_gio PASSED [ 50%]
tuan-07/test_product_detail.py::test_cuon_tim_san_pham_cuoi_bang_uiautomator PASSED [ 75%]
tuan-07/test_product_detail.py::test_phan_tu_cu_nem_stale_element_va_tim_san_pham_sai PASSED [100%]

4 passed in 83.36s (0:01:23)
```

- Báo cáo HTML tự chứa riêng cho tuần 7: `tuan-07/report.html` (4/4 PASSED, xuất qua `python tuan-07/test_product_detail.py` hoặc `pytest tuan-07/test_product_detail.py --html=tuan-07/report.html --self-contained-html -v`, có tùy biến tiêu đề và cột mô tả test case trong `tuan-07/conftest.py`).
- Ảnh minh chứng trong `tuan-07/anh/`:
- `01_man_chi_tiet_san_pham.png`
- `02_chi_tiet_cuon_va_them_gio.png`
- `03_chi_tiet_san_pham_cuoi.png`
- `04_ket_qua_pytest_4_passed.png`

## 6. Ghi chú theo từng thành viên

- **A48546 (Trưởng nhóm – ktphu1612):** Chạy thí nghiệm không wait / có wait, khảo sát locator màn `test-Inventory item page`, viết `test_product_detail.py` và chạy kiểm chứng 4/4 PASSED trên `Pixel_7`.
- **A48942:** Viết đặc tả `tuan-07/testcases.md`, đối chiếu các hàm `3.6`, `5.1`, `7.19`, `7.1` và giải thích sự khác nhau giữa `visibility_of_element_located` và `element_to_be_clickable`.
- **A48268 (Đinh Văn Thanh):** Kiểm tra tham số cuộn `mobile: scrollGesture` (`left`, `top`, `width`, `height`, `direction`, `percent`) và xác minh thao tác `driver.back()` quay về `PRODUCTS`.
- **A49047 (Lê Văn Việt):** Thử nghiệm `UiScrollable` với `AppiumBy.ANDROID_UIAUTOMATOR` và kiểm chứng cơ chế phát sinh `StaleElementReferenceException` khi pop màn hình chi tiết.

## 7. Ghi chú về việc dùng AI

- Nhóm hỏi AI về cú pháp `mobile: scrollGesture` của UiAutomator2 và biểu thức `UiScrollable` trên Android.
- Khi viết ca `StaleElementReferenceException`, AI ban đầu gợi ý truy cập phần tử màn `PRODUCTS` sau khi bấm vào chi tiết, nhưng chạy thực tế trên Swag Labs lại **không ném lỗi** do stack navigator vẫn giữ màn cũ; nhóm tự kiểm chứng và sửa sang gọi `driver.back()` để pop màn chi tiết thì mới phát sinh đúng `StaleElementReferenceException`.
