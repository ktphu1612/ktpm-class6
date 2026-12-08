"""
Tuần 6 - Báo cáo chuyên đề tài liệu & Chức năng 1: Sắp xếp sản phẩm (Nhóm A1).

Mục tài liệu selenium-python áp dụng:
    - 5.1 Explicit Waits (WebDriverWait, EC.visibility_of_element_located, EC.element_to_be_clickable)
    - 5.2 Implicit Waits (driver.implicitly_wait và quy tắc đặt lại về 0 trước khi dùng Explicit Wait)
    - 7.5 Locate elements By (AppiumBy.ACCESSIBILITY_ID, find_elements)
    - 7.1 Exceptions (TimeoutException, StaleElementReferenceException)

4 bài kiểm thử trên màn hình PRODUCTS của ứng dụng Swag Labs (Android):
    1. TC-SORT-01: Sắp xếp giá từ thấp đến cao -> sản phẩm đầu tiên rẻ nhất ($7.99)
    2. TC-SORT-02: Sắp xếp tên từ Z đến A      -> thứ tự tên giảm dần
    3. TC-SORT-03: Sắp xếp giá từ cao đến thấp -> minh họa implicitly_wait đúng cách ($49.99)
    4. TC-SORT-04: Tìm tiêu chí không tồn tại  -> ném TimeoutException, bấm Cancel giữ nguyên thứ tự

Cách chạy (từ thư mục gốc của kho mã):
    pytest tuan-06/test_sort_products.py -v
"""

import os
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Địa chỉ Appium server đang chạy trên máy
APPIUM_SERVER = "http://127.0.0.1:4723"

# Tên thiết bị / máy ảo Android, xem bằng lệnh: adb devices
DEVICE_NAME = "emulator-5554"

# Tài khoản kiểm thử trên Swag Labs
TEN_DANG_NHAP = "standard_user"
MAT_KHAU = "secret_sauce"

# Thư mục lưu ảnh minh chứng khi bật biến môi trường SAVE_SCREENSHOTS=1
THU_MUC_ANH = Path(__file__).resolve().parent / "anh"


def tao_driver():
    """Kết nối tới Appium server bằng webdriver.Remote và mở ứng dụng Swag Labs."""
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = DEVICE_NAME
    options.udid = DEVICE_NAME
    options.app_package = "com.swaglabsmobileapp"
    options.app_activity = "com.swaglabsmobileapp.MainActivity"

    # Giữ trạng thái an toàn trên Android 14/15 (tránh lỗi quyền pm clear)
    options.no_reset = True
    options.adb_exec_timeout = 120000
    options.new_command_timeout = 300

    return webdriver.Remote(APPIUM_SERVER, options=options)


def dong_app(driver):
    """Đóng phiên Appium an toàn để không làm treo session tiếp theo."""
    try:
        driver.implicitly_wait(0)
        driver.quit()
    except Exception:
        pass


def luu_anh_neu_bat(driver, ten_file):
    """Lưu ảnh chụp màn hình vào tuan-06/anh/ khi biến SAVE_SCREENSHOTS=1."""
    if os.environ.get("SAVE_SCREENSHOTS") == "1":
        THU_MUC_ANH.mkdir(parents=True, exist_ok=True)
        driver.save_screenshot(str(THU_MUC_ANH / ten_file))


def dang_xuat(driver):
    """Đăng xuất về màn hình Login để bài kiểm thử tiếp theo bắt đầu từ thứ tự mặc định A->Z."""
    try:
        # Luôn đặt implicit wait về 0 trước khi dùng WebDriverWait (mục 5.2)
        driver.implicitly_wait(0)
        nut_menu = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-Menu"))
        )
        nut_menu.click()

        nut_logout = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-LOGOUT"))
        )
        nut_logout.click()

        WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
        )
    except Exception:
        pass


def dang_nhap_vao_products(driver):
    """Đảm bảo đăng nhập mới từ màn Login để danh sách sản phẩm luôn ở mặc định A -> Z."""
    # Nếu app đang mở sẵn ở PRODUCTS từ phiên trước thì đăng xuất trước để reset thứ tự sắp xếp
    if not driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Username"):
        if driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Menu"):
            dang_xuat(driver)

    o_ten = WebDriverWait(driver, 30).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
    )
    o_ten.clear()
    o_ten.send_keys(TEN_DANG_NHAP)

    o_mk = WebDriverWait(driver, 30).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Password"))
    )
    o_mk.clear()
    o_mk.send_keys(MAT_KHAU)

    nut_login = WebDriverWait(driver, 30).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-LOGIN"))
    )
    nut_login.click()

    # Chờ màn hình PRODUCTS và ít nhất 1 tiêu đề sản phẩm hiển thị
    WebDriverWait(driver, 45).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS"))
    )
    WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Item title"))
    )


def mo_hop_thoai_sap_xep(driver):
    """Bấm nút lọc (test-Modal Selector Button) và chờ hộp thoại sắp xếp hiển thị."""
    nut_sap_xep = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-Modal Selector Button"))
    )
    nut_sap_xep.click()

    # Chờ hộp thoại chứa các tùy chọn sắp xếp xuất hiện hoàn toàn
    return WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Selector container"))
    )


def chon_kieu_sap_xep(driver, ten_tuy_chon, ten_san_pham_cu=None):
    """Mở hộp thoại sắp xếp, chọn một tiêu chí và chờ danh sách sản phẩm cập nhật xong."""
    mo_hop_thoai_sap_xep(driver)

    # Tìm đúng tùy chọn theo văn bản hiển thị trong hộp thoại Sort
    locator_tuy_chon = (
        AppiumBy.XPATH,
        f'//android.widget.TextView[@text="{ten_tuy_chon}"]',
    )
    o_tuy_chon = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable(locator_tuy_chon)
    )
    o_tuy_chon.click()

    # Chờ hộp thoại sắp xếp đóng hẳn rồi chờ tiêu đề đầu tiên cập nhật lại
    WebDriverWait(driver, 15).until(
        EC.invisibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Selector container"))
    )

    def danh_sach_da_cap_nhat(d):
        try:
            cac_ten = d.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item title")
            if not cac_ten:
                return False
            ten_dau = cac_ten[0].text
            if not ten_dau:
                return False
            if ten_san_pham_cu is not None:
                return ten_dau != ten_san_pham_cu
            return True
        except StaleElementReferenceException:
            # Danh sách đang vẽ lại (re-render), tiếp tục chờ ở vòng lặp polling kế tiếp
            return False

    WebDriverWait(driver, 15).until(danh_sach_da_cap_nhat)


def lay_danh_sach_ten_san_pham(driver):
    """Lấy danh sách tên các sản phẩm đang hiển thị bằng find_elements + ACCESSIBILITY_ID."""
    cac_phan_tu = driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item title")
    return [pt.text.strip() for pt in cac_phan_tu if pt.text.strip()]


def lay_danh_sach_gia_san_pham(driver):
    """Lấy danh sách giá dạng chuỗi và dạng số thực (float) của các sản phẩm đang hiển thị."""
    cac_phan_tu = driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Price")
    gia_chuoi = [pt.text.strip() for pt in cac_phan_tu if pt.text.strip()]
    gia_so = [float(g.replace("$", "").strip()) for g in gia_chuoi]
    return gia_chuoi, gia_so


def test_sap_xep_gia_thap_den_cao():
    """TC-SORT-01: Chọn Price (low to high) -> sản phẩm đầu tiên là rẻ nhất ($7.99)."""
    driver = tao_driver()
    try:
        dang_nhap_vao_products(driver)
        ten_ban_dau = lay_danh_sach_ten_san_pham(driver)[0]

        chon_kieu_sap_xep(driver, "Price (low to high)", ten_san_pham_cu=ten_ban_dau)
        luu_anh_neu_bat(driver, "01_sap_xep_gia_thap_den_cao.png")

        danh_sach_ten = lay_danh_sach_ten_san_pham(driver)
        gia_chuoi, gia_so = lay_danh_sach_gia_san_pham(driver)

        assert len(danh_sach_ten) >= 2, "Không lấy được đủ danh sách sản phẩm hiển thị"
        assert len(gia_so) >= 2, "Không lấy được đủ giá sản phẩm hiển thị"
        assert danh_sach_ten[0] == "Sauce Labs Onesie", (
            f"Sản phẩm rẻ nhất phải đứng đầu, thực tế: {danh_sach_ten[0]}"
        )
        assert gia_chuoi[0] == "$7.99", f"Giá đầu tiên phải là $7.99, thực tế: {gia_chuoi[0]}"
        assert gia_so == sorted(gia_so), f"Danh sách giá chưa tăng dần: {gia_chuoi}"
    finally:
        dang_xuat(driver)
        dong_app(driver)


def test_sap_xep_ten_z_den_a():
    """TC-SORT-02: Chọn Name (Z to A) -> sản phẩm đầu tiên là Test.allTheThings() T-Shirt (Red)."""
    driver = tao_driver()
    try:
        dang_nhap_vao_products(driver)
        ten_ban_dau = lay_danh_sach_ten_san_pham(driver)[0]

        chon_kieu_sap_xep(driver, "Name (Z to A)", ten_san_pham_cu=ten_ban_dau)
        luu_anh_neu_bat(driver, "02_sap_xep_ten_z_den_a.png")

        danh_sach_ten = lay_danh_sach_ten_san_pham(driver)

        assert len(danh_sach_ten) >= 2, "Không lấy được đủ danh sách tên sản phẩm"
        assert danh_sach_ten[0] == "Test.allTheThings() T-Shirt (Red)", (
            f"Sản phẩm đứng đầu khi sắp Z->A không đúng: {danh_sach_ten[0]}"
        )
        assert danh_sach_ten == sorted(danh_sach_ten, reverse=True), (
            f"Danh sách tên chưa giảm dần từ Z đến A: {danh_sach_ten}"
        )
    finally:
        dang_xuat(driver)
        dong_app(driver)


def test_sap_xep_gia_cao_den_thap_voi_implicit_wait():
    """TC-SORT-03: Minh họa 5.2 Implicit Waits khi sắp xếp Price (high to low)."""
    driver = tao_driver()
    try:
        dang_nhap_vao_products(driver)
        ten_ban_dau = lay_danh_sach_ten_san_pham(driver)[0]

        # Minh họa mục 5.2: bật implicitly_wait(5) khi dùng trực tiếp find_element / find_elements
        driver.implicitly_wait(5)
        driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-Modal Selector Button").click()
        driver.find_element(
            AppiumBy.XPATH, '//android.widget.TextView[@text="Price (high to low)"]'
        ).click()

        # Theo khuyến nghị chính thức mục 5.2: luôn đặt implicitly_wait về 0 trước khi dùng WebDriverWait
        driver.implicitly_wait(0)
        WebDriverWait(driver, 15).until(
            EC.invisibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Selector container"))
        )
        WebDriverWait(
            driver,
            15,
            ignored_exceptions=(StaleElementReferenceException, IndexError),
        ).until(lambda d: lay_danh_sach_ten_san_pham(d)[0] != ten_ban_dau)
        luu_anh_neu_bat(driver, "03_sap_xep_gia_cao_den_thap.png")

        danh_sach_ten = lay_danh_sach_ten_san_pham(driver)
        gia_chuoi, gia_so = lay_danh_sach_gia_san_pham(driver)

        assert danh_sach_ten[0] == "Sauce Labs Fleece Jacket", (
            f"Sản phẩm đắt nhất phải đứng đầu, thực tế: {danh_sach_ten[0]}"
        )
        assert gia_chuoi[0] == "$49.99", f"Giá đầu tiên phải là $49.99, thực tế: {gia_chuoi[0]}"
        assert gia_so == sorted(gia_so, reverse=True), (
            f"Danh sách giá chưa giảm dần: {gia_chuoi}"
        )
    finally:
        driver.implicitly_wait(0)
        dang_xuat(driver)
        dong_app(driver)


def test_tieu_chi_sap_xep_khong_ton_tai_nem_timeout_va_huy():
    """TC-SORT-04 (Trường hợp sai / ngoại lệ): chờ tiêu chí sai ném TimeoutException, bấm Cancel giữ nguyên."""
    driver = tao_driver()
    try:
        dang_nhap_vao_products(driver)
        ten_truoc_khi_mo = lay_danh_sach_ten_san_pham(driver)[0]

        mo_hop_thoai_sap_xep(driver)
        luu_anh_neu_bat(driver, "04_hop_thoai_sap_xep.png")

        # Minh họa mục 7.1 Exceptions: chờ một lựa chọn không tồn tại trong 3 giây -> phải ném TimeoutException
        driver.implicitly_wait(0)
        with pytest.raises(TimeoutException):
            WebDriverWait(driver, 3).until(
                EC.visibility_of_element_located(
                    (AppiumBy.XPATH, '//android.widget.TextView[@text="Price (invalid)"]')
                )
            )

        # Bấm nút Cancel để đóng hộp thoại sắp xếp
        nut_huy = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((AppiumBy.XPATH, '//android.widget.TextView[@text="Cancel"]'))
        )
        nut_huy.click()

        WebDriverWait(driver, 15).until(
            EC.invisibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Selector container"))
        )
        WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS"))
        )

        # Xác nhận thứ tự sản phẩm giữ nguyên sau khi hủy
        ten_sau_khi_huy = lay_danh_sach_ten_san_pham(driver)[0]
        assert ten_sau_khi_huy == ten_truoc_khi_mo, (
            f"Sau khi bấm Cancel thứ tự không được đổi: trước={ten_truoc_khi_mo}, sau={ten_sau_khi_huy}"
        )
    finally:
        dang_xuat(driver)
        dong_app(driver)
