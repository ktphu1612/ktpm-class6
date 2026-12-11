"""
Tuần 7 - Chờ đúng lúc (Waits) & Chức năng 2: Chi tiết sản phẩm & quay lại (Nhóm A1).

Mục tài liệu selenium-python áp dụng:
    - 3.6 History and location (driver.back() điều hướng quay lại)
    - 5.1 Explicit Waits (WebDriverWait, expected_conditions, không dùng time.sleep)
    - 7.19 Remote WebDriver (execute_script với mobile: scrollGesture, back, get_window_size)
    - 7.1 Exceptions (StaleElementReferenceException, TimeoutException)

4 bài kiểm thử trên màn hình Chi tiết sản phẩm của ứng dụng Swag Labs (Android):
    1. TC-DETAIL-01: Mở chi tiết sản phẩm, đối chiếu tên & giá rồi driver.back() về PRODUCTS
    2. TC-DETAIL-02: Cuộn màn chi tiết bằng mobile: scrollGesture và bấm ADD TO CART
    3. TC-DETAIL-03: Cuộn tìm sản phẩm ở cuối danh sách bằng AppiumBy.ANDROID_UIAUTOMATOR (UiScrollable)
    4. TC-DETAIL-04: Phần tử ở màn cũ ném StaleElementReferenceException & tìm sản phẩm sai ném TimeoutException

Cách chạy (từ thư mục gốc của kho mã):
    pytest tuan-07/test_product_detail.py -v

Cách chạy và xuất báo cáo HTML riêng cho tuần 7 (tuan-07/report.html):
    pytest tuan-07/test_product_detail.py --html=tuan-07/report.html --self-contained-html -v
    # hoặc chạy trực tiếp bằng Python (tự động gọi pytest và xuất tuan-07/report.html):
    python tuan-07/test_product_detail.py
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

APPIUM_SERVER = os.environ.get("APPIUM_SERVER", "http://127.0.0.1:4723")
DEVICE_NAME = os.environ.get("DEVICE_NAME", "emulator-5554")
TEN_DANG_NHAP = "standard_user"
MAT_KHAU = "secret_sauce"
THU_MUC_ANH = Path(__file__).resolve().parent / "anh"
FILE_BAO_CAO = Path(__file__).resolve().parent / "report.html"


def tao_driver():
    """Khởi tạo phiên Appium kết nối tới Swag Labs trên Android."""
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = DEVICE_NAME
    options.udid = DEVICE_NAME
    options.app_package = "com.swaglabsmobileapp"
    options.app_activity = "com.swaglabsmobileapp.MainActivity"
    options.no_reset = True
    options.adb_exec_timeout = 120000
    options.new_command_timeout = 300
    return webdriver.Remote(APPIUM_SERVER, options=options)


def dong_app(driver):
    """Đóng phiên Appium an toàn."""
    try:
        driver.quit()
    except Exception:
        pass


def luu_anh_neu_bat(driver, ten_file):
    """Lưu ảnh chụp màn hình vào tuan-07/anh/ khi bật SAVE_SCREENSHOTS=1."""
    if os.environ.get("SAVE_SCREENSHOTS") == "1":
        THU_MUC_ANH.mkdir(parents=True, exist_ok=True)
        driver.save_screenshot(str(THU_MUC_ANH / ten_file))


def dang_xuat(driver):
    """Đăng xuất để đưa app về màn hình Login (reset trạng thái sạch cho bài sau)."""
    try:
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
    """Đảm bảo đăng nhập mới từ màn Login để vào danh sách PRODUCTS sạch."""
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

    WebDriverWait(driver, 30).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-LOGIN"))
    ).click()

    WebDriverWait(driver, 45).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS"))
    )
    WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Item title"))
    )


def cuon_xuong_man_hinh(driver, percent=0.8):
    """Cuộn màn hình xuống dưới bằng lệnh chuẩn UiAutomator2 'mobile: scrollGesture'."""
    kich_thuoc = driver.get_window_size()
    return driver.execute_script(
        "mobile: scrollGesture",
        {
            "left": int(kich_thuoc["width"] * 0.1),
            "top": int(kich_thuoc["height"] * 0.25),
            "width": int(kich_thuoc["width"] * 0.8),
            "height": int(kich_thuoc["height"] * 0.55),
            "direction": "down",
            "percent": percent,
        },
    )


def doc_ten_va_gia_chi_tiet(driver):
    """Đọc tên và giá đang hiển thị trên màn hình chi tiết sản phẩm."""
    khung_mo_ta = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Description"))
    )
    cac_chu = khung_mo_ta.find_elements(AppiumBy.XPATH, ".//android.widget.TextView")
    ten_chi_tiet = cac_chu[0].text.strip()

    # Giá nằm phía dưới mô tả; nếu chưa thấy trọn vẹn thì cuộn nhẹ bằng mobile: scrollGesture
    if not driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Price"):
        cuon_xuong_man_hinh(driver, percent=0.5)
    o_gia = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Price"))
    )
    gia_chi_tiet = o_gia.text.strip()
    return ten_chi_tiet, gia_chi_tiet


def lay_so_luong_gio_hang(driver):
    """Đọc con số hiển thị trên biểu tượng giỏ hàng (trả về '' nếu giỏ đang trống)."""
    o_gio = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Cart"))
    )
    cac_text = o_gio.find_elements(AppiumBy.XPATH, ".//android.widget.TextView")
    return cac_text[0].text.strip() if cac_text else ""


def test_mo_chi_tiet_doi_chieu_ten_gia_va_quay_lai():
    """TC-DETAIL-01: Mở chi tiết sản phẩm đầu tiên, kiểm tra tên/giá khớp danh sách và back() về PRODUCTS."""
    driver = tao_driver()
    try:
        dang_nhap_vao_products(driver)

        # Lấy tên và giá của sản phẩm đầu tiên trên màn hình PRODUCTS
        ten_danh_sach = driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item title")[0].text.strip()
        gia_danh_sach = driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Price")[0].text.strip()

        # Bấm mở chi tiết sản phẩm
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-Item title"))
        ).click()

        WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Inventory item page"))
        )
        luu_anh_neu_bat(driver, "01_man_chi_tiet_san_pham.png")

        ten_chi_tiet, gia_chi_tiet = doc_ten_va_gia_chi_tiet(driver)
        assert ten_chi_tiet == ten_danh_sach, (
            f"Tên ở chi tiết ({ten_chi_tiet}) khác danh sách ({ten_danh_sach})"
        )
        assert gia_chi_tiet == gia_danh_sach, (
            f"Giá ở chi tiết ({gia_chi_tiet}) khác danh sách ({gia_danh_sach})"
        )

        # Minh họa mục 3.6 & 7.19: dùng driver.back() quay lại màn hình danh sách PRODUCTS
        driver.back()
        man_products = WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS"))
        )
        assert man_products.is_displayed(), "Không quay lại được màn hình PRODUCTS sau driver.back()"
    finally:
        dang_xuat(driver)
        dong_app(driver)


def test_cuon_chi_tiet_bang_scroll_gesture_va_them_vao_gio():
    """TC-DETAIL-02: Cuộn màn chi tiết bằng mobile: scrollGesture để thấy ADD TO CART và thêm vào giỏ."""
    driver = tao_driver()
    try:
        dang_nhap_vao_products(driver)

        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-Item title"))
        ).click()
        WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Inventory item page"))
        )

        # Cuộn xuống bằng mobile: scrollGesture cho tới khi thấy nút ADD TO CART
        for _ in range(3):
            if driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART"):
                break
            cuon_xuong_man_hinh(driver, percent=0.8)

        nut_them = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART"))
        )
        nut_them.click()

        # Chờ nút đổi thành REMOVE và badge giỏ hàng cập nhật thành 1
        nut_xoa = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-REMOVE"))
        )
        assert nut_xoa.is_displayed(), "Nút không chuyển sang REMOVE sau khi bấm ADD TO CART"

        WebDriverWait(driver, 15).until(lambda d: lay_so_luong_gio_hang(d) == "1")
        luu_anh_neu_bat(driver, "02_chi_tiet_cuon_va_them_gio.png")
        assert lay_so_luong_gio_hang(driver) == "1", "Biểu tượng giỏ hàng phải hiện số 1"

        # Dọn sạch giỏ hàng rồi bấm BACK TO PRODUCTS
        nut_xoa.click()
        WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART"))
        )
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-BACK TO PRODUCTS"))
        ).click()
        WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS"))
        )
    finally:
        dang_xuat(driver)
        dong_app(driver)


def test_cuon_tim_san_pham_cuoi_bang_uiautomator():
    """TC-DETAIL-03: Dùng AppiumBy.ANDROID_UIAUTOMATOR (UiScrollable) cuộn tìm sản phẩm cuối danh sách."""
    driver = tao_driver()
    try:
        dang_nhap_vao_products(driver)

        ten_muc_tieu = "Test.allTheThings() T-Shirt (Red)"
        # Dùng UiScrollable tự động cuộn ScrollView tới đúng sản phẩm nằm ngoài khung nhìn ban đầu
        bieu_thuc_uiautomator = (
            'new UiScrollable(new UiSelector().scrollable(true))'
            f'.scrollIntoView(new UiSelector().text("{ten_muc_tieu}"))'
        )
        o_san_pham_cuoi = WebDriverWait(driver, 25).until(
            EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, bieu_thuc_uiautomator))
        )
        o_san_pham_cuoi.click()

        WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Inventory item page"))
        )
        luu_anh_neu_bat(driver, "03_chi_tiet_san_pham_cuoi.png")

        ten_chi_tiet, gia_chi_tiet = doc_ten_va_gia_chi_tiet(driver)
        assert ten_chi_tiet == ten_muc_tieu, f"Mở sai sản phẩm: {ten_chi_tiet}"
        assert gia_chi_tiet == "$15.99", f"Giá của {ten_muc_tieu} phải là $15.99, thực tế: {gia_chi_tiet}"

        # Quay lại màn PRODUCTS bằng driver.back()
        driver.back()
        WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS"))
        )
    finally:
        dang_xuat(driver)
        dong_app(driver)


def test_phan_tu_cu_nem_stale_element_va_tim_san_pham_sai():
    """TC-DETAIL-04 (Ngoại lệ): Kiểm chứng StaleElementReferenceException sau driver.back() và tìm sản phẩm sai."""
    driver = tao_driver()
    try:
        dang_nhap_vao_products(driver)

        # Mở màn hình chi tiết sản phẩm rồi lưu tham chiếu nút BACK TO PRODUCTS
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-Item title"))
        ).click()
        o_nut_quay_lai = WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-BACK TO PRODUCTS"))
        )

        # Gọi driver.back() để pop màn chi tiết khỏi ngăn xếp điều hướng -> phần tử cũ bị gỡ khỏi cây UI
        driver.back()
        WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS"))
        )

        # Minh họa mục 7.1 Exceptions: tương tác lại phần tử của màn chi tiết đã bị đóng -> StaleElementReferenceException
        with pytest.raises(StaleElementReferenceException):
            o_nut_quay_lai.click()

        # Kiểm chứng tìm tên sản phẩm không tồn tại bằng ANDROID_UIAUTOMATOR -> TimeoutException
        with pytest.raises(TimeoutException):
            WebDriverWait(driver, 3).until(
                EC.visibility_of_element_located(
                    (
                        AppiumBy.ANDROID_UIAUTOMATOR,
                        'new UiSelector().text("San Pham Khong Ton Tai 999")',
                    )
                )
            )
    finally:
        dang_xuat(driver)
        dong_app(driver)


def chay_va_xuat_bao_cao():
    """Chạy toàn bộ 4 test case tuần 7 và tự động xuất báo cáo HTML tại tuan-07/report.html."""
    duong_dan_file = str(Path(__file__).resolve())
    return pytest.main(
        [
            duong_dan_file,
            "-v",
            f"--html={FILE_BAO_CAO}",
            "--self-contained-html",
        ]
    )


if __name__ == "__main__":
    raise SystemExit(chay_va_xuat_bao_cao())
