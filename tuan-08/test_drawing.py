"""
Tuần 8 - API nâng cao & Chức năng 3: Màn DRAWING & hộp thoại quyền (Nhóm A1).

Mục tài liệu selenium-python áp dụng:
    - 7.2 Action Chains (ActionBuilder, PointerInput touch, pointer_down, move_to, pointer_up, mobile: dragGesture)
    - 3.5 Popup dialogs (driver.switch_to.alert, EC.alert_is_present)
    - 7.20 WebElement (element.screenshot, element.rect, click)

3 bài kiểm thử trên màn hình Menu -> DRAWING của ứng dụng Swag Labs (Android):
    1. TC-DRAW-01: Vẽ nét bằng ActionBuilder + PointerInput (touch), chụp ảnh phần tử đối chiếu và bấm CLEAR
    2. TC-DRAW-02: Vẽ bằng mobile: dragGesture, bấm SAVE và xử lý hộp thoại quyền / xác nhận bằng switch_to.alert
    3. TC-DRAW-03: Bấm SAVE khi khung vẽ trống -> không hiện hộp thoại (NoAlertPresentException)

Cách chạy riêng tuần 8:
    pytest tuan-08/test_drawing.py -v

Chạy toàn bộ suite T4-T8 và xuất báo cáo HTML:
    pytest tuan-04 tuan-05 tuan-06 tuan-07 tuan-08 --html=tuan-08/report.html --self-contained-html -v
"""

import os
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import NoAlertPresentException, TimeoutException
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

APPIUM_SERVER = "http://127.0.0.1:4723"
DEVICE_NAME = "emulator-5554"
TEN_DANG_NHAP = "standard_user"
MAT_KHAU = "secret_sauce"
THU_MUC_ANH = Path(__file__).resolve().parent / "anh"


def tao_driver():
    """Khởi tạo phiên Appium kết nối tới Swag Labs."""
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


def luu_anh_phan_tu_neu_bat(element, ten_file):
    """Lưu ảnh phần tử vào tuan-08/anh/ bằng element.screenshot() khi SAVE_SCREENSHOTS=1."""
    if os.environ.get("SAVE_SCREENSHOTS") == "1":
        THU_MUC_ANH.mkdir(parents=True, exist_ok=True)
        element.screenshot(str(THU_MUC_ANH / ten_file))


def luu_anh_man_hinh_neu_bat(driver, ten_file):
    """Lưu ảnh toàn màn hình vào tuan-08/anh/ khi SAVE_SCREENSHOTS=1."""
    if os.environ.get("SAVE_SCREENSHOTS") == "1":
        THU_MUC_ANH.mkdir(parents=True, exist_ok=True)
        driver.save_screenshot(str(THU_MUC_ANH / ten_file))


def dang_xuat(driver):
    """Đăng xuất về màn hình Login."""
    try:
        # Đóng alert nếu còn treo trên màn hình
        try:
            driver.switch_to.alert.accept()
        except Exception:
            pass
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-Menu"))
        ).click()
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-LOGOUT"))
        ).click()
        WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-Username"))
        )
    except Exception:
        pass


def mo_man_drawing(driver):
    """Đăng nhập và điều hướng Menu -> DRAWING, trả về phần tử WebView vùng vẽ."""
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

    # Mở Menu và chọn DRAWING
    WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-Menu"))
    ).click()
    WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-DRAWING"))
    ).click()

    WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, "test-DRAWING-SCREEN"))
    )
    return WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located((AppiumBy.CLASS_NAME, "android.webkit.WebView"))
    )


def test_ve_net_bang_action_builder_va_xoa_bang_clear(tmp_path):
    """TC-DRAW-01: Vẽ nét bằng ActionBuilder + PointerInput (touch), chụp ảnh phần tử và xóa bằng CLEAR."""
    driver = tao_driver()
    try:
        canvas = mo_man_drawing(driver)

        # Chụp ảnh phần tử canvas trước khi vẽ (mục 7.20 WebElement.screenshot)
        anh_truoc = tmp_path / "canvas_truoc.png"
        assert canvas.screenshot(str(anh_truoc)), "Không chụp được ảnh phần tử canvas trước khi vẽ"
        bytes_truoc = anh_truoc.read_bytes()
        luu_anh_phan_tu_neu_bat(canvas, "01_canvas_truoc_khi_ve.png")

        # Minh họa mục 7.2 Action Chains: ActionBuilder + PointerInput(touch) + pointer_down + move_to + pointer_up
        ngon_tay = PointerInput(interaction.POINTER_TOUCH, "touch")
        chuoi_thao_tac = ActionBuilder(driver, mouse=ngon_tay)
        chuoi_thao_tac.pointer_action.move_to(canvas, -200, -250)
        chuoi_thao_tac.pointer_action.pointer_down()
        chuoi_thao_tac.pointer_action.move_to(canvas, 200, 150)
        chuoi_thao_tac.pointer_action.pointer_up()
        chuoi_thao_tac.perform()

        # Chờ đến khi ảnh chụp phần tử canvas thay đổi (chứng tỏ nét vẽ đã render lên WebView)
        WebDriverWait(driver, 10).until(lambda d: canvas.screenshot_as_png != bytes_truoc)
        anh_sau_ve = tmp_path / "canvas_sau_ve.png"
        assert canvas.screenshot(str(anh_sau_ve)), "Không chụp được ảnh phần tử canvas sau khi vẽ"
        bytes_sau_ve = anh_sau_ve.read_bytes()
        luu_anh_phan_tu_neu_bat(canvas, "02_canvas_sau_ve_action_builder.png")

        assert bytes_sau_ve != bytes_truoc, "Ảnh canvas sau khi vẽ phải khác ảnh canvas trống"

        # Bấm CLEAR và kiểm tra nét vẽ được xóa sạch khỏi canvas
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-CLEAR"))
        ).click()

        WebDriverWait(driver, 10).until(lambda d: canvas.screenshot_as_png != bytes_sau_ve)
        anh_sau_xoa = tmp_path / "canvas_sau_xoa.png"
        assert canvas.screenshot(str(anh_sau_xoa)), "Không chụp được ảnh phần tử sau khi bấm CLEAR"
        assert anh_sau_xoa.read_bytes() != bytes_sau_ve, "Bấm CLEAR nhưng nét vẽ chưa biến mất"
    finally:
        dang_xuat(driver)
        dong_app(driver)


def test_ve_bang_drag_gesture_va_luu_xu_ly_hop_thoai_alert(tmp_path):
    """TC-DRAW-02: Vẽ bằng mobile: dragGesture, bấm SAVE và xử lý hộp thoại bằng switch_to.alert."""
    driver = tao_driver()
    try:
        canvas = mo_man_drawing(driver)
        khung = canvas.rect
        bytes_truoc = canvas.screenshot_as_png

        # Minh họa execute_script("mobile: dragGesture") tính tọa độ động theo khung phần tử
        driver.execute_script(
            "mobile: dragGesture",
            {
                "startX": int(khung["x"] + khung["width"] * 0.25),
                "startY": int(khung["y"] + khung["height"] * 0.35),
                "endX": int(khung["x"] + khung["width"] * 0.75),
                "endY": int(khung["y"] + khung["height"] * 0.55),
                "speed": 900,
            },
        )
        WebDriverWait(driver, 10).until(lambda d: canvas.screenshot_as_png != bytes_truoc)
        luu_anh_phan_tu_neu_bat(canvas, "03_canvas_sau_drag_gesture.png")

        # Bấm SAVE và xử lý hộp thoại quyền / hộp thoại lưu thành công bằng switch_to.alert (mục 3.5)
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-SAVE"))
        ).click()

        WebDriverWait(driver, 15).until(EC.alert_is_present())
        hop_thoai = driver.switch_to.alert
        noi_dung = hop_thoai.text

        # Nếu là hộp thoại xin quyền bộ nhớ Android thì chấp nhận rồi chờ hộp thoại xác nhận lưu ảnh
        if "Allow" in noi_dung or "access" in noi_dung.lower():
            hop_thoai.accept()
            WebDriverWait(driver, 15).until(EC.alert_is_present())
            hop_thoai = driver.switch_to.alert
            noi_dung = hop_thoai.text

        luu_anh_man_hinh_neu_bat(driver, "04_hop_thoai_luu_thanh_cong.png")
        assert "Drawing saved successfully" in noi_dung, (
            f"Thông báo lưu bản vẽ không đúng mong đợi: {noi_dung!r}"
        )
        hop_thoai.accept()

        # Đảm bảo sau khi bấm OK hộp thoại đã đóng hẳn
        WebDriverWait(driver, 10).until(lambda d: not EC.alert_is_present()(d))
    finally:
        dang_xuat(driver)
        dong_app(driver)


def test_luu_khi_chua_ve_khong_hien_hop_thoai_alert():
    """TC-DRAW-03 (Ngoại lệ): Bấm SAVE khi khung vẽ trống thì không xuất hiện hộp thoại alert."""
    driver = tao_driver()
    try:
        mo_man_drawing(driver)

        # Đảm bảo khung vẽ trống rồi bấm SAVE
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-CLEAR"))
        ).click()
        WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "test-SAVE"))
        ).click()

        # Chờ tối đa 3 giây: không được có hộp thoại nào hiện ra
        with pytest.raises(TimeoutException):
            WebDriverWait(driver, 3).until(EC.alert_is_present())

        # Gọi trực tiếp switch_to.alert phải ném NoAlertPresentException
        with pytest.raises(NoAlertPresentException):
            _ = driver.switch_to.alert.text
    finally:
        dang_xuat(driver)
        dong_app(driver)
