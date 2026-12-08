"""
Tuần 11 – Bộ kiểm thử tổng hợp theo kiến trúc Page Object Model (Nhóm A1).

Bao trọn Đăng nhập (Tuần 5) + 5 chức năng đã thực hiện (Tuần 6 → Tuần 10):
    1. Đăng nhập (3 ca): hợp lệ, tài khoản bị khóa, bỏ trống mật khẩu
    2. Sắp xếp sản phẩm – T6 (3 ca): Price low→high, Name Z→A, tiêu chí sai (TimeoutException)
    3. Chi tiết sản phẩm & quay lại – T7 (2 ca): đối chiếu + scrollGesture thêm giỏ + back(), StaleElement
    4. Màn DRAWING & hộp thoại quyền – T8 (2 ca): ActionBuilder + CLEAR, dragGesture + SAVE alert
    5. Màn giỏ hàng YOUR CART – T9 (2 ca): thêm 2 xóa 1 + CONTINUE SHOPPING, giỏ trống
    6. Xoay màn hình Portrait/Landscape – T10 (2 ca): xoay dọc ↔ ngang kiểm tra hình học & ảnh, khóa xoay mặc định

Cách chạy và xuất báo cáo HTML tự chứa:
    pytest tuan-11/tests --html=tuan-11/report.html --self-contained-html -v
"""

import pytest
from selenium.common.exceptions import (
    InvalidElementStateException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from conftest import MAT_KHAU, TEN_DANG_NHAP, dat_cho_phep_xoay_android
from locators import MenuLocators, ProductsLocators
from pages.cart_page import CartPage
from pages.drawing_page import DrawingPage
from pages.login_page import LoginPage
from pages.product_detail_page import ProductDetailPage
from pages.products_page import ProductsPage


# ==============================================================================
# 1. ĐĂNG NHẬP (TUẦN 5 – POM: LoginPage + BasePageElement descriptor)
# ==============================================================================


def test_pom_01_dang_nhap_thanh_cong(login_page):
    """Đăng nhập hợp lệ bằng standard_user vào được màn hình PRODUCTS."""
    login_page.login(TEN_DANG_NHAP, MAT_KHAU)
    products = ProductsPage(login_page.driver).wait_loaded()
    assert products.is_loaded()


def test_pom_02_dang_nhap_tai_khoan_bi_khoa(login_page):
    """Tài khoản locked_out_user hiện đúng thông báo bị khóa."""
    login_page.login("locked_out_user", MAT_KHAU)
    thong_bao = login_page.get_error_message()
    assert "locked out" in thong_bao, f"Thông báo không đúng: {thong_bao}"


def test_pom_03_dang_nhap_bo_trong_mat_khau(login_page):
    """Bỏ trống mật khẩu hiện đúng thông báo 'Password is required'."""
    login_page.login(TEN_DANG_NHAP, "")
    thong_bao = login_page.get_error_message()
    assert "Password is required" in thong_bao, f"Thông báo không đúng: {thong_bao}"


# ==============================================================================
# 2. CHỨC NĂNG 1 – SẮP XẾP SẢN PHẨM (TUẦN 6 – POM: ProductsPage)
# ==============================================================================


def test_pom_04_sap_xep_gia_thap_den_cao(products_page):
    """Chọn Price (low to high) -> sản phẩm đầu tiên là Sauce Labs Onesie ($7.99)."""
    products_page.sort_by("Price (low to high)")
    ten = products_page.get_visible_titles()
    gia_chuoi, gia_so = products_page.get_visible_prices()
    assert ten[0] == "Sauce Labs Onesie"
    assert gia_chuoi[0] == "$7.99"
    assert gia_so == sorted(gia_so)


def test_pom_05_sap_xep_ten_z_den_a(products_page):
    """Chọn Name (Z to A) -> sản phẩm đầu tiên là Test.allTheThings() T-Shirt (Red)."""
    products_page.sort_by("Name (Z to A)")
    ten = products_page.get_visible_titles()
    assert ten[0] == "Test.allTheThings() T-Shirt (Red)"
    assert ten == sorted(ten, reverse=True)


def test_pom_06_sap_xep_tieu_chi_sai_nem_timeout_va_huy(products_page):
    """Tìm tiêu chí không tồn tại ném TimeoutException; bấm Cancel giữ nguyên danh sách."""
    ten_truoc = products_page.get_visible_titles()[0]
    products_page.open_sort_modal()
    with pytest.raises(TimeoutException):
        WebDriverWait(products_page.driver, 3).until(
            EC.visibility_of_element_located(ProductsLocators.sort_option_by_text("Price (invalid)"))
        )
    products_page.cancel_sort_modal()
    assert products_page.get_visible_titles()[0] == ten_truoc


# ==============================================================================
# 3. CHỨC NĂNG 2 – CHI TIẾT SẢN PHẨM & QUAY LẠI (TUẦN 7 – POM: ProductDetailPage)
# ==============================================================================


def test_pom_07_chi_tiet_doi_chieu_cuon_them_gio_va_back(products_page):
    """Mở chi tiết khớp tên/giá, cuộn mobile: scrollGesture thêm vào giỏ, rồi driver.back() về PRODUCTS."""
    ten_ds = products_page.get_visible_titles()[0]
    gia_ds = products_page.get_visible_prices()[0][0]

    products_page.open_first_product_detail()
    detail = ProductDetailPage(products_page.driver).wait_loaded()
    ten_ct, gia_ct = detail.get_title_and_price()
    assert ten_ct == ten_ds and gia_ct == gia_ds

    detail.scroll_to_add_to_cart_and_click()
    assert detail.get_cart_badge() == "1"

    detail.go_back()
    assert products_page.is_loaded()


def test_pom_08_chi_tiet_phan_tu_cu_nem_stale_element(products_page):
    """Sau khi gọi driver.back() đóng màn chi tiết, tương tác lại nút cũ ném StaleElementReferenceException."""
    products_page.open_first_product_detail()
    detail = ProductDetailPage(products_page.driver).wait_loaded()
    nut_back_cu = detail.get_back_button()

    detail.go_back()
    assert products_page.is_loaded()

    with pytest.raises(StaleElementReferenceException):
        nut_back_cu.click()


# ==============================================================================
# 4. CHỨC NĂNG 3 – MÀN DRAWING & HỘP THOẠI QUYỀN (TUẦN 8 – POM: DrawingPage)
# ==============================================================================


def test_pom_09_drawing_ve_action_builder_va_clear(products_page):
    """Vẽ nét bằng ActionBuilder + PointerInput (touch), đối chiếu screenshot và xóa bằng CLEAR."""
    products_page.open_drawing()
    drawing = DrawingPage(products_page.driver).wait_loaded()

    truoc, sau_ve = drawing.draw_stroke_with_action_builder()
    assert sau_ve != truoc

    drawing.clear_canvas()
    WebDriverWait(drawing.driver, 10).until(lambda _d: drawing.get_canvas().screenshot_as_png != sau_ve)


def test_pom_10_drawing_ve_drag_gesture_va_luu_alert(products_page):
    """Vẽ bằng mobile: dragGesture, bấm SAVE và xử lý hộp thoại qua switch_to.alert."""
    products_page.open_drawing()
    drawing = DrawingPage(products_page.driver).wait_loaded()

    truoc, sau_ve = drawing.draw_stroke_with_drag_gesture()
    assert sau_ve != truoc

    noi_dung = drawing.save_and_accept_alert()
    assert "Drawing saved successfully" in noi_dung


# ==============================================================================
# 5. CHỨC NĂNG 4 – MÀN GIỎ HÀNG YOUR CART (TUẦN 9 – POM: CartPage)
# ==============================================================================


def test_pom_11_gio_hang_them_hai_xoa_mot_va_tiep_tuc(products_page):
    """Thêm 2 sản phẩm -> kiểm tra YOUR CART -> xóa 1 món còn badge 1 -> CONTINUE SHOPPING."""
    ten_sp = products_page.get_visible_titles()[:2]
    gia_sp = products_page.get_visible_prices()[0][:2]

    products_page.add_first_available_products(2)
    products_page.open_cart()

    cart = CartPage(products_page.driver).wait_loaded()
    danh_sach = cart.get_items()
    assert len(danh_sach) == 2
    assert danh_sach[0] == {"ten": ten_sp[0], "gia": gia_sp[0], "so_luong": "1"}
    assert danh_sach[1] == {"ten": ten_sp[1], "gia": gia_sp[1], "so_luong": "1"}

    cart.remove_first_item()
    assert cart.get_cart_badge() == "1"
    assert cart.get_items()[0]["ten"] == ten_sp[1]

    cart.continue_shopping()
    assert products_page.is_loaded()


def test_pom_12_gio_hang_trong_khong_co_san_pham(products_page):
    """Mở YOUR CART khi chưa thêm sản phẩm -> danh sách trống, không có badge số lượng."""
    assert products_page.get_cart_badge() == ""
    products_page.open_cart()

    cart = CartPage(products_page.driver).wait_loaded()
    assert len(cart.get_items()) == 0

    cart.continue_shopping()
    assert products_page.is_loaded()


# ==============================================================================
# 6. CHỨC NĂNG 5 – XOAY MÀN HÌNH PORTRAIT / LANDSCAPE (TUẦN 10 – POM)
# ==============================================================================


def test_pom_13_xoay_man_hinh_portrait_va_landscape(products_page, tmp_path):
    """Xoay màn hình PORTRAIT -> LANDSCAPE -> PORTRAIT, kiểm tra get_window_size, size, location và screenshot."""
    dat_cho_phep_xoay_android(True)
    driver = products_page.driver

    assert driver.orientation == "PORTRAIT"
    kt_doc = driver.get_window_size()
    assert kt_doc["width"] < kt_doc["height"]
    products_doc_rect = products_page.wait_visible(ProductsLocators.SCREEN).rect
    anh_doc = tmp_path / "pom_portrait.png"
    assert driver.save_screenshot(str(anh_doc)) and anh_doc.stat().st_size > 0

    # Xoay sang LANDSCAPE (Swag Labs tạo lại Activity về Login -> đăng nhập lại trên màn ngang)
    products_page.set_orientation("LANDSCAPE")
    assert driver.orientation == "LANDSCAPE"
    kt_ngang = driver.get_window_size()
    assert kt_ngang["width"] > kt_ngang["height"]

    WebDriverWait(driver, 20).until(
        lambda d: d.find_elements(*ProductsLocators.SCREEN)
        or d.find_elements(*LoginPage.username.locator)
    )
    if driver.find_elements(*LoginPage.username.locator):
        LoginPage(driver).login(TEN_DANG_NHAP, MAT_KHAU)
        products_page.wait_loaded()

    products_ngang = products_page.wait_visible(ProductsLocators.SCREEN)
    cart_ngang = products_page.wait_visible(MenuLocators.CART_BUTTON)
    assert products_ngang.rect != products_doc_rect
    assert cart_ngang.size["width"] > 0 and cart_ngang.location["x"] + cart_ngang.size["width"] <= kt_ngang["width"]

    anh_ngang = tmp_path / "pom_landscape.png"
    assert driver.save_screenshot(str(anh_ngang)) and anh_ngang.stat().st_size > 0

    # Trả về PORTRAIT
    products_page.set_orientation("PORTRAIT")
    assert driver.orientation == "PORTRAIT"


def test_pom_14_khoa_xoay_mac_dinh_nem_invalid_element_state(products_page):
    """Ở cấu hình mặc định Android (khóa dọc của Swag Labs), xoay ngang ném InvalidElementStateException."""
    dat_cho_phep_xoay_android(False)
    driver = products_page.driver
    assert driver.orientation == "PORTRAIT"
    with pytest.raises(InvalidElementStateException):
        driver.orientation = "LANDSCAPE"
    assert driver.orientation == "PORTRAIT"
