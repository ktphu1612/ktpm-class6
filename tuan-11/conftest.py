"""
pytest fixtures cho bộ kiểm thử Page Object Tuần 11 (Nhóm A1).

- `driver` (scope="session"): mở 1 phiên Appium duy nhất cho cả đợt chạy giúp tiết kiệm thời gian khởi tạo.
- `app_sach` (scope="function"): khởi động lại tiến trình Swag Labs sạch về màn Login trước mỗi test case,
  và luôn khôi phục hướng màn hình PORTRAIT + cờ xoay Android trong teardown.
- `login_page` / `products_page`: trả về đối tượng Page Object sẵn sàng sử dụng trong từng bài test.
"""

import subprocess
import sys
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Cho phép import trực tiếp `locators`, `elements`, `pages.*` dù chạy pytest từ thư mục gốc hay tuan-11/
TUAN_11_DIR = Path(__file__).resolve().parent
if str(TUAN_11_DIR) not in sys.path:
    sys.path.insert(0, str(TUAN_11_DIR))

from locators import LoginLocators  # noqa: E402
from pages.login_page import LoginPage  # noqa: E402
from pages.products_page import ProductsPage  # noqa: E402

APPIUM_SERVER = "http://127.0.0.1:4723"
DEVICE_NAME = "emulator-5554"
APP_PACKAGE = "com.swaglabsmobileapp"
APP_ACTIVITY = "com.swaglabsmobileapp.MainActivity"
TEN_DANG_NHAP = "standard_user"
MAT_KHAU = "secret_sauce"


def dat_cho_phep_xoay_android(bat: bool):
    """Bật/tắt bỏ qua khóa hướng màn hình của app trên Android khi chạy bài kiểm thử xoay."""
    subprocess.run(
        [
            "adb",
            "-s",
            DEVICE_NAME,
            "shell",
            "wm",
            "set-ignore-orientation-request",
            "true" if bat else "false",
        ],
        check=False,
        capture_output=True,
        text=True,
    )


@pytest.fixture(scope="session")
def driver():
    """Khởi tạo 1 phiên Appium dùng chung cho toàn bộ suite Page Object."""
    dat_cho_phep_xoay_android(False)
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = DEVICE_NAME
    options.udid = DEVICE_NAME
    options.app_package = APP_PACKAGE
    options.app_activity = APP_ACTIVITY
    options.no_reset = True
    options.adb_exec_timeout = 120000
    options.new_command_timeout = 300

    drv = webdriver.Remote(APPIUM_SERVER, options=options)
    yield drv

    try:
        drv.orientation = "PORTRAIT"
    except Exception:
        pass
    dat_cho_phep_xoay_android(False)
    try:
        drv.terminate_app(APP_PACKAGE)
    except Exception:
        pass
    try:
        drv.quit()
    except Exception:
        pass


@pytest.fixture(scope="function")
def app_sach(driver):
    """Đưa Swag Labs về màn Login sạch ở hướng PORTRAIT trước mỗi test case."""
    driver.implicitly_wait(0)
    dat_cho_phep_xoay_android(False)
    try:
        if driver.orientation != "PORTRAIT":
            driver.orientation = "PORTRAIT"
    except Exception:
        pass

    # Đóng mọi alert còn sót nếu có
    try:
        driver.switch_to.alert.accept()
    except Exception:
        pass

    # Khởi động lại tiến trình Swag Labs để reset sạch giỏ hàng, sắp xếp và phiên đăng nhập
    for _ in range(2):
        driver.terminate_app(APP_PACKAGE)
        driver.activate_app(APP_PACKAGE)
        try:
            WebDriverWait(driver, 25).until(
                EC.visibility_of_element_located(LoginLocators.USERNAME_INPUT)
            )
            break
        except TimeoutException:
            continue
    else:
        WebDriverWait(driver, 25).until(
            EC.visibility_of_element_located(LoginLocators.USERNAME_INPUT)
        )

    yield driver

    # Dọn dẹp sau mỗi test case: đảm bảo luôn trở về PORTRAIT và tắt cờ xoay
    driver.implicitly_wait(0)
    try:
        driver.switch_to.alert.accept()
    except Exception:
        pass
    try:
        if driver.orientation != "PORTRAIT":
            driver.orientation = "PORTRAIT"
    except Exception:
        pass
    dat_cho_phep_xoay_android(False)


@pytest.fixture(scope="function")
def login_page(app_sach):
    """Trả về LoginPage đã mở sẵn màn hình Đăng nhập sạch."""
    return LoginPage(app_sach)


@pytest.fixture(scope="function")
def products_page(login_page):
    """Đăng nhập sẵn bằng standard_user và trả về ProductsPage đã tải xong."""
    login_page.login(TEN_DANG_NHAP, MAT_KHAU)
    return ProductsPage(login_page.driver).wait_loaded()
