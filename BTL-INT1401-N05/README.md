# Kiểm thử Android • INT1401 • Nhóm N05

**Sauce Labs My Demo App 2.3.0 (27) · Android · 16–17/12/2026**
Nguyễn Vũ Khanh (A48376) phụ trách giỏ hàng và khung tích hợp. Bản 0.2 tổng hợp năm thành viên. Chưa đủ điều kiện nộp cuối kỳ.

[Hồ sơ Excel](HoSo/INT1401_Nhom05_HoSoKiemThu.xlsx) · [Đặc tả](HoSo/INT1401_Nhom05_DacTaYeuCau.docx) · [Kế hoạch](HoSo/INT1401_Nhom05_KeHoachKiemThu.docx) · [Tổng kết](HoSo/INT1401_Nhom05_BaoCaoTongKet.docx) · [Dashboard ngoại tuyến](Dashboard.html)

## Kết quả thực tế

[Nguyễn Vũ Khanh – A48376](BangChung/A48376/) lưu [24 kết quả JSON và báo cáo lượt một](BangChung/A48376/L1/). Đối chiếu từng mã với ảnh trong [anh/](anh/). Ví dụ TC-01 có [kết quả](BangChung/A48376/L1/TC-01.json) và [ảnh](anh/TC-01-L1.png).

| Phạm vi | Bằng chứng |
|---|---|
| TC-01–08 thêm hàng, TC-09–16 đổi số lượng, TC-17–24 xóa hàng | [8 bộ dữ liệu, mỗi bộ 3 điểm kiểm tra](BangChung/A48376/L1/kq.xml). Đạt 24/24. |
| TC-25 đăng nhập và đặt đơn mô phỏng | [Xem đơn](BangChung/Demo/review.png) · [Hoàn tất](anh/TC-25-L1.png). Một Backpack giá 29,99 USD cộng 5,99 USD vận chuyển. |
| TC-26 cấp quyền vị trí khi thiếu GMS | [Ảnh ứng dụng dừng](anh/TC-26-L1.png) · [Log BUG-01](BangChung/A48376/L1/BUG-01.txt). BUG-01 chờ xác nhận YC-36. Chưa tạo Jira. |
| Lặp cùng phiên bản | [9/9 bài pytest](BangChung/A48376/kiemtra.xml). Quá trình lặp trên cùng APK không thay thế L2 sau sửa. |
| GitHub Actions | [Lần chạy 49734764910](https://github.com/ktphu1612/ktpm-class6/actions/runs/49734764910) thành công. Tải N05-API34 trong Artifacts để xem HTML, Allure, JUnit, ảnh và log. |

### Tổng hợp trước sửa

[Dashboard](Dashboard.html) và [nhật ký nhóm](NhatKy/NhatKy_N05.docx) ghi nhận 71 ca, 65 đạt, 4 không đạt, TC-58 bị chặn do DNS và TC-26 chờ xác nhận. Sheet 10 có 71 dòng L1 và 10 dòng L2 của Việt. Dùng L2 khi trùng mã. Ảnh AVD của Việt có hậu tố L1 do kịch bản đặt tên, đối chiếu theo thư mục L2 và thời điểm trong JSON. Chưa có bộ ảnh gốc L1 của Việt trong repo.

- [Khanh L3](BangChung/A48376/L3/result.xml) đạt 9/9 bài, bao phủ TC-01–25. [Việt L3](BangChung/A49047/L3/result.xml) đạt 6/10 ca. DNS chặn TC-58. BTL14 thiếu GMS nên bỏ qua TC-61, TC-62, TC-71. Giữ nguyên tên ảnh do script sinh trong mỗi thư mục.
- Sheet 13 ghi số lượt chạy tự động. KBA-11 và KBA-12 có ca xfail được dự kiến trước, vẫn tính không đạt ở sheet 10. Chưa có lượt kiểm thử sau sửa.
- BUG-A48942-01 → [BUG-02](anh/BUG-02.png) cho TC-38. BUG-A48268-01 → [BUG-03](anh/BUG-03.png) cho TC-49 và TC-66. BUG-A48268-02 → [BUG-04](anh/BUG-04.png) cho TC-69. Cần xác minh quy tắc thẻ demo ở YC-27. BUG-01 vẫn hoãn.
- TC-62 kiểm tra dừng và bật lại theo dõi với GMS nên ghép vào YC-35. TC-26 kiểm tra thiếu GMS ở YC-36. TC-58 chưa xác minh được chính sách HTTP.

## Kiểm thử trên GitHub

Tạo nhánh từ bản mới nhất đã có workflow N05 rồi mở Pull Request. GitHub chạy bộ pytest trong `kichban_tu_dong` khi mở PR, mở lại, chuyển sang chờ duyệt hoặc đẩy thêm commit. Lần chạy mới thay thế lần đang chạy trên cùng PR. Các file Excel và Word vẫn cần người rà soát nội dung.

Mở **Checks → N05 Android 14 → android** để xem từng bước. Trong **Actions**, mở lần chạy tương ứng để tải **N05-API34**. Giải nén và mở `index.html` để xem báo cáo pytest. Kết quả Allure nằm trong `report`. Nếu chưa đến bước pytest, xem log của bước bị lỗi.

Sau khi merge vào `main`, GitHub chạy lại kiểm thử. Nếu đạt, artifact **N05-main** kèm mã commit chứa bản ZIP của thư mục BTL và workflow. Nhóm vẫn duyệt và merge thủ công.

## Kiểm tra trước khi gửi PR

- **Sheet 03.** Ghi nguồn, phiên bản và cách kiểm chứng từng yêu cầu. Nếu là “Phỏng đoán”, hỏi cô hoặc chủ hệ thống. Ghi lại câu trả lời, ngày, nguồn và cập nhật mức tin cậy phù hợp trước khi kết luận lỗi. Việc tái hiện triệu chứng không tự chứng minh hành vi mong đợi.
- **Ví dụ TC-26.** Trên AVD thiếu GMS, log ghi ứng dụng dừng. YC-36 chưa được duyệt nên để trống kết luận ở sheet 10, giải thích ở cột L và dùng dấu “—” ở sheet 14. BUG-01 giữ mã để truy vết, tạm hoãn phân loại. Chỉ tính lỗi đã xác nhận khi tổng hợp chỉ số.
- **Sheet 06 và 07A.** Thử cả dữ liệu hợp lệ, không hợp lệ và biên có căn cứ. Ví dụ tài khoản khóa, URL sai, trường bắt buộc trống, danh sách ở phần tử đầu và cuối. Nếu có giới hạn n, thử n−1, n, n+1 khi thao tác được. Nếu không có biên số thì ghi rõ lý do và kiểm tra chuyển trạng thái. Có thể bổ sung dữ liệu cho ca hiện có, ghi kết quả từng biến thể riêng.
- **Mẫu 3A.** Xem [test_cart.py](kichban_tu_dong/test_cart.py). Mỗi bài KBA-10 đến KBA-13 có ba khối riêng. `# Arrange` chuẩn bị trạng thái và dữ liệu. `# Act` thao tác và lưu giá trị hoặc ảnh trước khi đổi màn hình. `# Assert` đối chiếu các giá trị đã lưu với kỳ vọng.
- **Dung lượng.** Bản tổng hợp đã dùng 22 bộ dữ liệu và 22 bước. Mỗi bạn dùng 3 mã DL và 3 bước. Mỗi bộ dữ liệu có thể ghi nhiều biến thể, mỗi bước có thể tham chiếu nhiều TC. Khi cần thêm dòng, thống nhất với người ghép trước khi mở rộng bảng, sao chép đúng định dạng và kiểm tra vùng công thức, danh sách chọn, ghi chú.

| Thành viên | DL và bước | Dòng ghép trong sheet 08 và 09 | Kịch bản | Mã sự cố tạm đầu tiên |
|---|---|---|---|---|
| Phú | DL-11–13, bước 11–13 | 17–19 | KBA-10 | BUG-A48546-01 |
| Minh | DL-14–16, bước 14–16 | 20–22 | KBA-11 | BUG-A48942-01 |
| Thanh | DL-17–19, bước 17–19 | 23–25 | KBA-12 | BUG-A48268-01 |
| Việt | DL-20–22, bước 20–22 | 26–28 | KBA-13 | BUG-A49047-01 |

## Từ sự cố đến Jira

1. Trên nhánh cá nhân, dùng `BUG-<MSSV>-<số thứ tự>` tăng từ 01. Tìm theo triệu chứng, phiên bản, TC và YC trước khi tạo mã mới. Nếu đã có sự cố, bổ sung bằng chứng vào mã cũ.
2. Sheet 11 ghi điều kiện ở I, bước tái hiện ở J, quan sát thực tế ở K, kỳ vọng và căn cứ ở L, đường dẫn bằng chứng ở P. Hậu điều kiện dọn dữ liệu thuộc sheet 07A cột K. Giữ ảnh lượt chạy `anh/TC-xx-L1.png` và thêm ảnh `anh/BUG-A48546-01.png` theo mã tạm.
3. Khi ghép, người tổng hợp giữ BUG-01, cấp số chung tiếp theo từ BUG-02 cho sự cố mới và ghi bảng đối chiếu mã tạm → mã chung trong PR. Đổi tên ảnh theo mã chung và cập nhật sheet 10, 11, 14, báo cáo cùng mọi liên kết. Ví dụ [anh/BUG-01.png](anh/BUG-01.png).
4. Khi nhóm mở Jira, người phụ trách kiểm tra trùng và tạo một ticket cho mỗi lỗi đã xác nhận trên board chung. Ghi mã BUG, YC, TC, bản APK, môi trường, bước, thực tế, kỳ vọng và ảnh. Với automation, đính kèm URL lần chạy Actions và tên artifact sau khi kiểm tra dữ liệu nhạy cảm. Lưu khóa và URL Jira tại cột T sheet 11.
5. Khi có bản sửa, kiểm thử lại đúng ca và chạy hồi quy. Ghi L2, ngày sửa, ảnh và kết quả vào sheet 10–11 trước khi đóng hoặc mở lại ticket. Workflow hiện tại chỉ xuất báo cáo, không tự tạo Jira.

## Chia phần thực hiện

Mở đúng bản Excel mang mã sinh viên trong ThanhVien. Mỗi bản sử dụng 18 tab của mẫu lớp. Các tiêu đề ca là gợi ý. Người phụ trách tự xác minh yêu cầu, phân tích dữ liệu, viết các bước và kết quả mong đợi trước khi chạy. Không ghi đè bản tổng hợp khi nhiều người cùng làm.

| Thành viên | Ba module | Yêu cầu | KB và PT | Ca dự kiến |
|---|---|---|---|---|
| [Kiều Thiên Phú](ThanhVien/A48546.xlsx) | Đăng nhập, đăng xuất, trạng thái phiên | 13–18 | 09–11 | 27–35 |
| [Bùi Anh Minh](ThanhVien/A48942.xlsx) | Danh mục, sắp xếp, chi tiết | 19–24 | 12–14 | 36–44 |
| [Nguyễn Vũ Khanh](HoSo/INT1401_Nhom05_HoSoKiemThu.xlsx) | Thêm, đổi số lượng, xóa | 01–12 | 01–06 | 01–24 |
| [Đinh Văn Thanh](ThanhVien/A48268.xlsx) | Giao hàng, thanh toán, xác nhận đơn | 25–30 | 15–17 | 45–53, 63–70 |
| [Lê Văn Việt](ThanhVien/A49047.xlsx) | Đánh giá, WebView, vị trí | 31–36 | 18–20 | 54–62, 71 |

YC-37, KB-07, TC-25 thuộc luồng chung. KB-08, TC-26 kiểm tra YC-36. Bản tổng hợp đã dùng đến TC-71. Khi thêm ca, cập nhật đúng dòng theo mã và mở rộng vùng nhập cùng danh sách chọn trước khi ghi. Giữ nguyên phần 07B và ghi chú cuối sheet 10.

## Chạy lại trên Android Studio

Dùng máy ảo thử riêng Android 14 API 34, x86_64, 720 × 1440, 320 dpi. Mở máy từ Device Manager. Máy thử cục bộ đã dùng BTL14 của Android Emulator trong SDK, ảnh default không có Google Play Services. Bản Google APIs dùng để so sánh riêng TC-26.

Dùng PowerShell tại thư mục BTL, có Android SDK platform-tools, JDK, Node 24, Python và Appium trên PATH. Nếu dùng bản SDK khác, đặt ANDROID_HOME và JAVA_HOME theo máy. Thay số thiết bị bằng kết quả adb devices. Chỉ cài vào máy ảo thử riêng.   

```powershell
adb devices
$env:ANDROID_SERIAL = "emulator-5560"
$apk = Join-Path $env:TEMP 'mda-2.3.0-27.apk'
$release = Get-Content Nguon/Release.json -Raw | ConvertFrom-Json
Invoke-WebRequest $release.browser_download_url -OutFile $apk
if ("sha256:" + (Get-FileHash $apk).Hash.ToLower() -ne $release.digest) { throw 'Sai SHA-256' }
adb install -r $apk
python -m pip install -r kichban_tu_dong/requirements.txt
npm install -g appium@3.8.0
appium driver install uiautomator2@8.7.0
appium --address 127.0.0.1 --port 4731
```

Nếu đã cài đúng phiên bản thì bỏ qua lệnh cài. Tại cửa sổ PowerShell thứ hai, dùng cùng số thiết bị. Bắt đầu từ danh mục A–Z, giỏ trống và đã đăng xuất. Nếu kịch bản dừng giữa chừng, dọn giỏ thử và đăng xuất trước khi chạy lại.

```powershell
$env:ANDROID_SERIAL = "emulator-5560"
python -m pytest kichban_tu_dong -v --junitxml=ketqua/result.xml --html=ketqua/index.html --self-contained-html --alluredir=ketqua/allure
```

Để chỉ chạy bộ đầu, dùng `python -m pytest "kichban_tu_dong/test_cart.py::test_cart[1]" -v`. Chuỗi này kiểm tra TC-01, TC-09 và TC-17. Thư mục ketqua tách khỏi bằng chứng đã chốt. TC-26 chạy riêng theo sheet 07. Không thực hiện giao dịch thật.

## Trước khi nộp

- Chờ [bộ hàm hộp trắng](HopTrang/README.md), bản sửa để kiểm thử lại và hồi quy, phân công được xác nhận, giờ công, duyệt kế hoạch, rà đủ 16 mục và hoàn tất Jira sau.
- Hồ sơ này giữ mẫu gốc, bỏ dữ liệu của nhóm khác, bỏ ví dụ minh họa trong vùng nhập và bỏ liên kết tới sổ bên ngoài. Chiều cao dòng giãn theo nội dung. Không đưa APK hoặc ổ đĩa máy ảo lên Git.
- Đóng gói INT1401_Nhom05.zip sau khi ghép. Dùng các tệp trong HoSo ở gốc gói cùng thư mục anh, kichban_tu_dong, BangChung, Nguon, HopTrang và nhật ký. Không nộp các bản nháp cá nhân thay hồ sơ tổng hợp.


## Khảo sát Sauce Labs My Demo App Android

**INT1401 · Nhóm N05 · 16/12/2026**
[Nhật ký Word](NhatKy/NhatKy_N05.docx) · [Bản PDF](NhatKy/NhatKy_N05.pdf) · [Log Geo Location](NhatKy/GeoLocation.txt)

Android 14 (API 34), AVD BTL14, ảnh hệ thống default x86_64, 720 × 1440. Khảo sát bằng ADB trên ứng dụng demo, dùng tài khoản mẫu và thông tin thanh toán giả. Đây là quan sát ban đầu để dựng SRS. Chưa đánh giá đạt hay không đạt theo yêu cầu chính thức.

[Nguồn APK 2.3.0 build 27](https://github.com/saucelabs/my-demo-app-android/releases/tag/2.3.0) · [Mã nguồn](https://github.com/saucelabs/my-demo-app-android)

Tệp `mda-2.3.0-27.apk` có SHA-256 đã đối chiếu với bản phát hành `bd3a3d6f2d50e076b2701ed2cc6a0ca82157b40a7033cf5be9f5d084b6591ec8`.

## Nhật ký và ảnh gốc

Thời gian theo máy chạy tại Việt Nam. Chọn số ảnh để xem từng bước.

### P1 · Danh mục và sắp xếp · 12:58:02 – 12:58:07

Mặc định theo tên A–Z. Sau khi chọn giá tăng dần, hai sản phẩm đầu là Onesie (7,99 USD) và Bike Light (9,99 USD).

[01](anh/01_Catalog.png) · [02](anh/02_Sort.png) · [03](anh/03_Price.png)

### P2 · Chi tiết và đánh giá · 12:58:12 – 12:58:31

Mở Backpack, chọn màu xanh dương và số lượng 2. Chạm sao thứ năm, ứng dụng cảm ơn. Thêm vào giỏ, huy hiệu hiển thị 2.

[04](anh/04_Backpack.png) · [05](anh/05_Detail.png) · [06](anh/06_Options.png) · [07](anh/07_Rating.png) · [08](anh/08_Add.png)

### P3 · Giỏ hàng · 12:58:32 – 12:58:48

Hai ba lô giá 59,98 USD. Giảm còn một, tổng còn 29,99 USD. Xóa mặt hàng cuối, màn hình hiện No Items và nút Go Shopping.

[09](anh/09_Cart.png) · [10](anh/10_Minus.png) · [11](anh/11_Empty.png)

### P4 · Đăng nhập khi mua · 12:58:58 – 12:59:11

Thêm lại một ba lô đen rồi thanh toán. Để trống cả hai ô, ứng dụng yêu cầu tên đăng nhập. Chọn tài khoản alice, ứng dụng báo tài khoản bị khóa.

[12](anh/12_Login.png) · [13](anh/13_Required.png) · [14](anh/14_Locked.png)

### P5 · Giao hàng và thẻ · 12:59:17 – 12:59:52

Tài khoản mẫu bod mở được biểu mẫu giao hàng. Gửi trống, 5 ô địa chỉ báo lỗi. Điền dữ liệu giả để sang bước thẻ. Gửi trống, cả 4 ô báo lỗi.

[15](anh/15_Address.png) · [16](anh/16_Validation.png) · [17](anh/17_Shipping.png) · [18](anh/18_Payment.png) · [19](anh/19_CardRequired.png)

### P6 · Xác nhận đơn · 13:00:04 – 13:00:20

Dùng thẻ thử. Giá 29,99 USD cộng phí DHL 5,99 USD thành 35,98 USD. Chọn Place Order, màn hình hiện Checkout Complete. Menu có Log Out.

[20](anh/20_Review.png) · [21](anh/21_Total.png) · [22](anh/22_Complete.png) · [23](anh/23_Menu.png)

### P7 · WebView và QR · 13:00:25 – 13:00:53

URL trống bị từ chối. https://example.com mở được trong ứng dụng. Cho phép camera một lần, máy quét hiển thị hình ảnh giả lập. Chưa giải mã QR.

[24](anh/24_WebView.png) · [25](anh/25_URL.png) · [26](anh/26_Site.png) · [27](anh/27_QR.png) · [28](anh/28_Camera.png)

### P8 · Vị trí · 13:00:56 – 13:01:26

Mở Geo Location và cấp quyền. Tọa độ trống, ứng dụng dừng hai lần. Log ghi LocationServices.API không khả dụng (SERVICE_INVALID). Cần thử lại với Google Play Services.

[29](anh/29_Geo.png) · [30](anh/30_Position.png) · [31](anh/31_Stop.png)

### P9 · Vẽ và tiện ích · 13:01:47 – 13:02:11

Vẽ dấu tích, Save báo đã lưu, Clear xóa nét. About xác nhận bản 2.3.0 (27). Vân tay chưa bật hoặc không hỗ trợ. Virtual USB chỉ mới mở hướng dẫn.

[32](anh/32_Permission.png) · [33](anh/33_Drawing.png) · [34](anh/34_Save.png) · [35](anh/35_Clear.png) · [36](anh/36_About.png) · [37](anh/37_Finger.png) · [38](anh/38_USB.png)

### P10 · Phiên và đặt lại · 13:02:21 – 13:02:56

Sau khi mở lại ứng dụng, menu hiện Log In. Đăng nhập rồi xác nhận Log Out, trở về Login. Reset App State báo đã đặt lại. Chỉ xem màn hình Crashes, không kích hoạt lỗi.

[39](anh/39_Restart.png) · [40](anh/40_Logout.png) · [41](anh/41_LoggedOut.png) · [42](anh/42_Reset.png) · [43](anh/43_ResetDone.png) · [44](anh/44_DebugMenu.png) · [45](anh/45_Debug.png)
