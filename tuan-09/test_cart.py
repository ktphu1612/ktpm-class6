"""
Tuần 9 - Chức năng 4: Màn giỏ hàng (YOUR CART) (Nhóm A1).

Mục tài liệu selenium-python áp dụng:
    - 5.1 Explicit Waits (WebDriverWait, EC.visibility_of_element_located, EC.element_to_be_clickable)
    - 7.20 WebElement (click, text, find_elements từ phần tử cha)
    - 4.3 By XPath (AppiumBy.XPATH đọc tên, giá, số lượng bên trong từng khối test-Item)

3 bài kiểm thử trên màn hình YOUR CART của ứng dụng Swag Labs (Android):
    1. TC-CART-01: Thêm 2 sản phẩm và đối chiếu đúng tên, giá, số lượng (QTY) trong YOUR CART
    2. TC-CART-02: Xóa 1 sản phẩm trong YOUR CART -> badge giảm từ 2 xuống 1 -> CONTINUE SHOPPING về PRODUCTS
    3. TC-CART-03: Mở YOUR CART khi giỏ trống -> danh sách rỗng, không có nút REMOVE

Cách chạy (từ thư mục gốc của kho mã):
    pytest tuan-09/test_cart.py -v
"""

import os
from pathlib import Path

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

APPIUM_SERVER = "http://127.0.0.1:4723"
DEVICE_NAME = "emulator-5554"
TEN_DANG_NHAP = "standard_user"
MAT_KHAU = "secret_sauce"
THU_MUC_ANH = Path(__file__).resolve().parent / "anh"


def tao_driver():
    """Khởi tạo phiên Appium kết nối tới ứng dụng Swag Labs."""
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
    """Đóng phiên Appium an toàn."""
    try:
        driver.quit()
    except Exception:
        pass


def luu_anh_neu_bat(driver, ten_file):
    """Lưu ảnh chụp màn hình vào tuan-09/anh/ khi SAVE_SCREENSHOTS=1."""
    if os.environ.get("SAVE_SCREENSHOTS") == "1":
        THU_MUC_ANH.mkdir(parents=True, exist_ok=True)
        driver.save_screenshot(str(THU_MUC_ANH / ten_file))


def khoi_dong_lai_sach(driver):
    """Đảm bảo ứng dụng đang ở màn hình Login sạch (tự khởi động lại tiến trình nếu cần)."""
    for _ in range(2):
        if driver.current_package != "com.swaglabsmobileapp":
            driver.activate_app("com.swaglabsmobileapp")
        try:
            WebDriverWait(driver, 25).until(
                EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
            )
            return
        except TimeoutException:
            driver.terminate_app("com.swaglabsmobileapp")
            driver.activate_app("com.swaglabsmobileapp")
    WebDriverWait(driver, 25).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
    )


def dang_xuat(driver):
    """Đóng tiến trình ứng dụng để phiên sau mở lại ở trạng thái Login và giỏ hàng sạch."""
    try:
        driver.terminate_app("com.swaglabsmobileapp")
    except Exception:
        pass


def dang_nhap_vao_products(driver):
    """Khởi động lại tiến trình sạch về Login rồi đăng nhập vào PRODUCTS với giỏ hàng trống."""
    khoi_dong_lai_sach(driver)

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


def lay_so_badge_gio_hang(driver):
    """Đọc số lượng hiển thị trên biểu tượng giỏ hàng ('' nếu giỏ đang trống)."""
    o_gio = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Cart"))
    )
    cac_text = o_gio.find_elements(AppiumBy.XPATH, ".//android.widget.TextView")
    return cac_text[0].text.strip() if cac_text else ""


def mo_man_your_cart(driver):
    """Bấm biểu tượng giỏ hàng và chờ màn hình YOUR CART hiển thị đầy đủ."""
    WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-Cart"))
    ).click()
    WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Cart Content"))
    )
    WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (AppiumBy.XPATH, '//android.widget.TextView[@text="YOUR CART"]')
        )
    )


def doc_danh_sach_trong_gio(driver):
    """Dùng find_elements + XPath tương đối (mục 4.3) đọc tên, giá, số lượng từng món trong YOUR CART."""
    cac_dong = driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item")
    ket_qua = []
    for dong in cac_dong:
        ten = dong.find_element(
            AppiumBy.XPATH,
            './/android.view.ViewGroup[@content-desc="test-Description"]/android.widget.TextView[1]',
        ).text.strip()
        gia = dong.find_element(
            AppiumBy.XPATH,
            './/android.view.ViewGroup[@content-desc="test-Price"]/android.widget.TextView[1]',
        ).text.strip()
        so_luong = dong.find_element(
            AppiumBy.XPATH,
            './/android.view.ViewGroup[@content-desc="test-Amount"]/android.widget.TextView[1]',
        ).text.strip()
        ket_qua.append({"ten": ten, "gia": gia, "so_luong": so_luong})
    return ket_qua


def bam_continue_shopping(driver):
    """Cuộn nếu cần rồi bấm nút CONTINUE SHOPPING để quay lại PRODUCTS."""
    if not driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-CONTINUE SHOPPING"):
        kt = driver.get_window_size()
        driver.execute_script(
            "mobile: scrollGesture",
            {
                "left": int(kt["width"] * 0.1),
                "top": int(kt["height"] * 0.3),
                "width": int(kt["width"] * 0.8),
                "height": int(kt["height"] * 0.55),
                "direction": "down",
                "percent": 0.8,
            },
        )
    WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-CONTINUE SHOPPING"))
    ).click()
    WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS"))
    )


def test_them_hai_san_pham_va_doi_chieu_trong_man_your_cart():
    """TC-CART-01: Thêm 2 sản phẩm từ PRODUCTS rồi kiểm tra tên, giá, QTY khớp trong YOUR CART."""
    driver = tao_driver()
    try:
        dang_nhap_vao_products(driver)

        # Lấy thông tin 2 sản phẩm đầu tiên trước khi thêm vào giỏ
        ten_sp = [e.text.strip() for e in driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item title")[:2]]
        gia_sp = [e.text.strip() for e in driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Price")[:2]]

        # Thêm lần lượt 2 sản phẩm đầu tiên
        driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART")[0].click()
        WebDriverWait(driver, 15).until(lambda d: lay_so_badge_gio_hang(d) == "1")

        driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART")[0].click()
        WebDriverWait(driver, 15).until(lambda d: lay_so_badge_gio_hang(d) == "2")

        # Mở màn YOUR CART và đối chiếu dữ liệu
        mo_man_your_cart(driver)
        luu_anh_neu_bat(driver, "01_your_cart_2_san_pham.png")

        danh_sach_gio = doc_danh_sach_trong_gio(driver)
        assert len(danh_sach_gio) == 2, f"Giỏ hàng phải có 2 sản phẩm, thực tế: {len(danh_sach_gio)}"
        assert danh_sach_gio[0] == {"ten": ten_sp[0], "gia": gia_sp[0], "so_luong": "1"}
        assert danh_sach_gio[1] == {"ten": ten_sp[1], "gia": gia_sp[1], "so_luong": "1"}
        assert lay_so_badge_gio_hang(driver) == "2"
    finally:
        dang_xuat(driver)
        dong_app(driver)


def test_xoa_san_pham_trong_your_cart_va_tiep_tuc_mua_hang():
    """TC-CART-02: Xóa 1 sản phẩm ngay trong YOUR CART -> còn 1 món, badge = 1 -> quay về PRODUCTS."""
    driver = tao_driver()
    try:
        dang_nhap_vao_products(driver)
        ten_san_pham_thu_2 = driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item title")[1].text.strip()

        # Thêm 2 sản phẩm rồi mở YOUR CART
        driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART")[0].click()
        WebDriverWait(driver, 15).until(lambda d: lay_so_badge_gio_hang(d) == "1")
        driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART")[0].click()
        WebDriverWait(driver, 15).until(lambda d: lay_so_badge_gio_hang(d) == "2")

        mo_man_your_cart(driver)

        # Bấm nút REMOVE của sản phẩm đầu tiên
        cac_nut_xoa = driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-REMOVE")
        assert len(cac_nut_xoa) == 2, "Phải có 2 nút REMOVE tương ứng 2 sản phẩm"
        cac_nut_xoa[0].click()

        # Chờ danh sách còn đúng 1 phần tử và badge giảm xuống 1
        WebDriverWait(driver, 15).until(
            lambda d: len(d.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item")) == 1
        )
        WebDriverWait(driver, 15).until(lambda d: lay_so_badge_gio_hang(d) == "1")
        luu_anh_neu_bat(driver, "02_your_cart_sau_khi_xoa_con_1.png")

        danh_sach_con_lai = doc_danh_sach_trong_gio(driver)
        assert len(danh_sach_con_lai) == 1
        assert danh_sach_con_lai[0]["ten"] == ten_san_pham_thu_2

        # Bấm CONTINUE SHOPPING quay về màn hình PRODUCTS
        bam_continue_shopping(driver)
        assert driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS").is_displayed()
    finally:
        dang_xuat(driver)
        dong_app(driver)


def test_mo_gio_hang_rong_khong_co_san_pham_va_nut_remove():
    """TC-CART-03 (Trường hợp biên): Mở YOUR CART khi chưa thêm sản phẩm -> giỏ trống, không có nút REMOVE."""
    driver = tao_driver()
    try:
        dang_nhap_vao_products(driver)
        assert lay_so_badge_gio_hang(driver) == "", "Giỏ hàng ban đầu phải trống (không có badge số)"

        mo_man_your_cart(driver)
        luu_anh_neu_bat(driver, "03_your_cart_trong.png")

        assert len(driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item")) == 0, (
            "Giỏ hàng trống không được hiển thị test-Item"
        )
        assert len(driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-REMOVE")) == 0, (
            "Giỏ hàng trống không được hiển thị nút test-REMOVE"
        )

        # Vẫn bấm CONTINUE SHOPPING để quay lại màn hình PRODUCTS bình thường
        bam_continue_shopping(driver)
        assert driver.find_element(AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS").is_displayed()
    finally:
        dang_xuat(driver)
        dong_app(driver)
