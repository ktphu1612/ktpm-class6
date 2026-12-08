"""
Tuần 10 - Chức năng 5: Xoay màn hình Portrait / Landscape (Nhóm A1).

Mục tài liệu selenium-python áp dụng:
    - 7.19 Remote WebDriver (driver.orientation, driver.get_window_size(), driver.save_screenshot())
    - 7.20 WebElement (element.size, element.location, is_displayed)
    - 8.7 Screenshot (save_screenshot chụp đối chiếu bố cục dọc và ngang)

3 bài kiểm thử trên Swag Labs (Android) – màn PRODUCTS và Chi tiết sản phẩm:
    1. TC-ORIENT-01: Xoay PRODUCTS từ PORTRAIT (width < height) sang LANDSCAPE (width > height) và về lại PORTRAIT
    2. TC-ORIENT-02: Xoay màn Chi tiết sản phẩm sang LANDSCAPE -> giữ nguyên tên sản phẩm, nút BACK hiển thị hợp lệ
    3. TC-ORIENT-03: Kiểm chứng cấu hình mặc định của Swag Labs (khóa portrait) ném InvalidElementStateException

Cách chạy (từ thư mục gốc của kho mã):
    pytest tuan-10/test_orientation.py -v
"""

import os
import subprocess
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import InvalidElementStateException, TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

APPIUM_SERVER = "http://127.0.0.1:4723"
DEVICE_NAME = "emulator-5554"
TEN_DANG_NHAP = "standard_user"
MAT_KHAU = "secret_sauce"
THU_MUC_ANH = Path(__file__).resolve().parent / "anh"


def dat_cho_phep_xoay_android(bat: bool):
    """Bật/tắt bỏ qua khóa hướng màn hình của app trên Android 13/14+ để kiểm thử xoay ngang."""
    gia_tri = "true" if bat else "false"
    subprocess.run(
        ["adb", "-s", DEVICE_NAME, "shell", "wm", "set-ignore-orientation-request", gia_tri],
        check=False,
        capture_output=True,
        text=True,
    )


def tao_driver():
    """Khởi tạo phiên Appium kết nối đúng emulator-5554."""
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = DEVICE_NAME
    options.udid = DEVICE_NAME
    options.app_package = "com.swaglabsmobileapp"
    options.app_activity = "com.swaglabsmobileapp.MainActivity"
    options.no_reset = True
    options.force_app_launch = True
    options.adb_exec_timeout = 120000
    options.new_command_timeout = 300
    return webdriver.Remote(APPIUM_SERVER, options=options)


def dong_app(driver):
    """Đưa hướng màn hình về PORTRAIT, khôi phục cờ Android và đóng phiên Appium."""
    try:
        driver.orientation = "PORTRAIT"
    except Exception:
        pass
    dat_cho_phep_xoay_android(False)
    try:
        driver.terminate_app("com.swaglabsmobileapp")
    except Exception:
        pass
    try:
        driver.quit()
    except Exception:
        pass


def luu_anh_minh_chung(driver, duong_dan_tam, ten_file_anh):
    """Chụp ảnh bằng save_screenshot() vào thư mục tạm (và tuan-10/anh/ nếu SAVE_SCREENSHOTS=1)."""
    assert driver.save_screenshot(str(duong_dan_tam)), "save_screenshot thất bại"
    assert duong_dan_tam.exists() and duong_dan_tam.stat().st_size > 0
    if os.environ.get("SAVE_SCREENSHOTS") == "1":
        THU_MUC_ANH.mkdir(parents=True, exist_ok=True)
        driver.save_screenshot(str(THU_MUC_ANH / ten_file_anh))


def dang_nhap_vao_products(driver):
    """Khởi động sạch về màn Login rồi đăng nhập vào màn hình PRODUCTS."""
    for _ in range(2):
        if driver.current_package != "com.swaglabsmobileapp":
            driver.activate_app("com.swaglabsmobileapp")
        try:
            WebDriverWait(driver, 25).until(
                EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
            )
            break
        except TimeoutException:
            driver.terminate_app("com.swaglabsmobileapp")
            driver.activate_app("com.swaglabsmobileapp")

    o_ten = WebDriverWait(driver, 25).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
    )
    o_ten.clear()
    o_ten.send_keys(TEN_DANG_NHAP)

    o_mk = WebDriverWait(driver, 25).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Password"))
    )
    o_mk.clear()
    o_mk.send_keys(MAT_KHAU)

    # Ở chế độ màn hình ngang (chiều cao nhỏ), bàn phím ảo có thể che nút LOGIN nên cần ẩn trước
    try:
        driver.hide_keyboard()
    except Exception:
        pass

    WebDriverWait(driver, 25).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-LOGIN"))
    ).click()
    WebDriverWait(driver, 45).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS"))
    )


def dien_dang_nhap_tai_cho(driver):
    """Nhập tài khoản vào màn hình Login hiện tại (không khởi động lại app, giữ nguyên orientation)."""
    o_ten = WebDriverWait(driver, 25).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
    )
    o_ten.clear()
    o_ten.send_keys(TEN_DANG_NHAP)

    o_mk = WebDriverWait(driver, 25).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Password"))
    )
    o_mk.clear()
    o_mk.send_keys(MAT_KHAU)

    # Ở chế độ màn hình ngang (chiều cao nhỏ), bàn phím ảo có thể che nút LOGIN nên cần ẩn trước
    try:
        driver.hide_keyboard()
    except Exception:
        pass

    WebDriverWait(driver, 25).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-LOGIN"))
    ).click()
    WebDriverWait(driver, 45).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS"))
    )


def test_xoay_man_hinh_products_portrait_va_landscape(tmp_path):
    """TC-ORIENT-01: Xoay màn PRODUCTS PORTRAIT -> LANDSCAPE -> PORTRAIT, đối chiếu size, location, screenshot."""
    dat_cho_phep_xoay_android(True)
    driver = tao_driver()
    try:
        driver.orientation = "PORTRAIT"
        dang_nhap_vao_products(driver)

        # 1. Đo kích thước cửa sổ và phần tử ở chế độ dọc (PORTRAIT)
        assert driver.orientation == "PORTRAIT"
        kt_doc = driver.get_window_size()
        assert kt_doc["width"] < kt_doc["height"], f"PORTRAIT phải có width < height: {kt_doc}"

        products_doc = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS"))
        )
        gio_doc = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Cart"))
        )
        size_products_doc = products_doc.size
        vi_tri_products_doc = products_doc.location
        assert gio_doc.size["width"] > 0 and gio_doc.size["height"] > 0
        luu_anh_minh_chung(driver, tmp_path / "products_portrait.png", "01_products_portrait.png")

        # 2. Xoay sang chế độ ngang (LANDSCAPE)
        driver.orientation = "LANDSCAPE"
        WebDriverWait(driver, 15).until(
            lambda d: d.get_window_size()["width"] > d.get_window_size()["height"]
        )
        assert driver.orientation == "LANDSCAPE"
        kt_ngang = driver.get_window_size()
        assert kt_ngang["width"] > kt_ngang["height"], f"LANDSCAPE phải có width > height: {kt_ngang}"

        # Chờ app render lại sau xoay (Swag Labs Android khởi tạo lại Activity về màn Login khi xoay)
        WebDriverWait(driver, 20).until(
            lambda d: d.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS")
            or d.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Username")
        )
        if driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Username"):
            dien_dang_nhap_tai_cho(driver)

        # 3. Đo lại size và location của PRODUCTS & Cart trên màn ngang (LANDSCAPE)
        products_ngang = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS"))
        )
        gio_ngang = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Cart"))
        )
        assert products_ngang.is_displayed()
        assert products_ngang.size != size_products_doc or products_ngang.location != vi_tri_products_doc, (
            "Hình học vùng PRODUCTS phải thay đổi khi chuyển từ PORTRAIT sang LANDSCAPE"
        )
        assert gio_ngang.size["width"] > 0 and gio_ngang.location["x"] + gio_ngang.size["width"] <= kt_ngang["width"]
        luu_anh_minh_chung(driver, tmp_path / "products_landscape.png", "02_products_landscape.png")

        # 4. Xoay trả về PORTRAIT và xác nhận khôi phục kích thước dọc
        driver.orientation = "PORTRAIT"
        WebDriverWait(driver, 15).until(
            lambda d: d.get_window_size()["width"] < d.get_window_size()["height"]
        )
        assert driver.orientation == "PORTRAIT"
    finally:
        dong_app(driver)


def test_hien_thi_chi_tiet_san_pham_o_che_do_landscape(tmp_path):
    """TC-ORIENT-02: Mở và kiểm tra màn Chi tiết sản phẩm ngay ở chế độ LANDSCAPE."""
    dat_cho_phep_xoay_android(True)
    driver = tao_driver()
    try:
        # Chuyển sang LANDSCAPE trước rồi đăng nhập và mở chi tiết sản phẩm ở màn ngang
        driver.orientation = "LANDSCAPE"
        WebDriverWait(driver, 15).until(
            lambda d: d.get_window_size()["width"] > d.get_window_size()["height"]
        )
        assert driver.orientation == "LANDSCAPE"
        kt_ngang = driver.get_window_size()

        WebDriverWait(driver, 25).until(
            lambda d: d.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Username")
            or d.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS")
        )
        if driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Username"):
            dien_dang_nhap_tai_cho(driver)

        # Ở màn hình ngang (height=1080), tiêu đề nằm ngay dưới ảnh nên dùng UiScrollable cuộn đúng tới tên sản phẩm
        o_sp_dau = WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable(
                (
                    AppiumBy.ANDROID_UIAUTOMATOR,
                    'new UiScrollable(new UiSelector().scrollable(true))'
                    '.scrollIntoView(new UiSelector().text("Sauce Labs Backpack"))',
                )
            )
        )
        o_sp_dau.click()

        nut_back = WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-BACK TO PRODUCTS"))
        )
        man_chi_tiet = WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Inventory item page"))
        )
        assert man_chi_tiet.is_displayed()
        assert nut_back.size["width"] > 0 and nut_back.size["height"] > 0
        assert 0 <= nut_back.location["x"] < kt_ngang["width"]
        assert 0 <= nut_back.location["y"] < kt_ngang["height"]
        luu_anh_minh_chung(driver, tmp_path / "detail_landscape.png", "03_chi_tiet_landscape.png")
    finally:
        dong_app(driver)


def test_khoa_xoay_mac_dinh_cua_app_nem_invalid_element_state():
    """TC-ORIENT-03 (Ngoại lệ): Ở cấu hình mặc định (khóa portrait trong manifest), xoay ngang ném InvalidElementStateException."""
    dat_cho_phep_xoay_android(False)
    driver = tao_driver()
    try:
        dang_nhap_vao_products(driver)
        assert driver.orientation == "PORTRAIT"
        kt_truoc = driver.get_window_size()
        assert kt_truoc["width"] < kt_truoc["height"]

        # Do MainActivity khai báo SCREEN_ORIENTATION_PORTRAIT, UiAutomator2 từ chối xoay ngang
        with pytest.raises(InvalidElementStateException):
            driver.orientation = "LANDSCAPE"

        assert driver.orientation == "PORTRAIT"
        kt_sau = driver.get_window_size()
        assert kt_sau["width"] < kt_sau["height"]
    finally:
        dong_app(driver)
