"""
Mục 6.2 (Page object classes) – BasePage dùng chung cho mọi màn hình Swag Labs.

Đóng gói toàn bộ thao tác WebDriverWait, tìm phần tử, cuộn màn hình, điều hướng quay lại,
chụp ảnh và xoay màn hình để các lớp trang con tái sử dụng sạch sẽ, không dùng time.sleep().
"""

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from locators import MenuLocators


class BasePage:
    """Lớp cơ sở cho toàn bộ Page Object trong bộ kiểm thử Swag Labs."""

    def __init__(self, driver, default_timeout: int = 25):
        self.driver = driver
        self.default_timeout = default_timeout

    def wait_visible(self, locator, timeout: int | None = None):
        """Chờ một phần tử hiển thị trên màn hình rồi trả về WebElement."""
        return WebDriverWait(self.driver, timeout or self.default_timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_clickable(self, locator, timeout: int | None = None):
        """Chờ một phần tử sẵn sàng bấm rồi trả về WebElement."""
        return WebDriverWait(self.driver, timeout or self.default_timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_invisible(self, locator, timeout: int | None = None):
        """Chờ một phần tử biến mất khỏi màn hình."""
        return WebDriverWait(self.driver, timeout or self.default_timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    def click(self, locator, timeout: int | None = None):
        """Chờ phần tử bấm được rồi thực hiện click()."""
        self.wait_clickable(locator, timeout).click()

    def find_all(self, locator):
        """Trả về danh sách các phần tử khớp locator bằng find_elements."""
        return self.driver.find_elements(*locator)

    def scroll_down(self, percent: float = 0.8):
        """Cuộn xuống bằng lệnh chuẩn UiAutomator2 'mobile: scrollGesture'."""
        kt = self.driver.get_window_size()
        return self.driver.execute_script(
            "mobile: scrollGesture",
            {
                "left": int(kt["width"] * 0.1),
                "top": int(kt["height"] * 0.25),
                "width": int(kt["width"] * 0.8),
                "height": int(kt["height"] * 0.55),
                "direction": "down",
                "percent": percent,
            },
        )

    def go_back(self):
        """Điều hướng quay lại bằng nút Back của thiết bị Android (driver.back())."""
        self.driver.back()

    def hide_keyboard_safe(self):
        """Ẩn bàn phím ảo nếu đang mở (bỏ qua nếu không mở)."""
        try:
            self.driver.hide_keyboard()
        except Exception:
            pass

    def get_cart_badge(self) -> str:
        """Đọc số lượng hiển thị trên biểu tượng giỏ hàng ('' nếu giỏ đang trống)."""
        o_gio = self.wait_visible(MenuLocators.CART_BUTTON, timeout=15)
        cac_text = o_gio.find_elements(*MenuLocators.CART_BADGE_TEXT)
        return cac_text[0].text.strip() if cac_text else ""

    def open_menu(self):
        """Mở menu trượt ở góc trên bên trái."""
        self.click(MenuLocators.MENU_BUTTON, timeout=15)

    def set_orientation(self, huong: str):
        """Xoay màn hình sang PORTRAIT hoặc LANDSCAPE và chờ kích thước cửa sổ cập nhật."""
        self.driver.orientation = huong
        if huong == "LANDSCAPE":
            WebDriverWait(self.driver, 15).until(
                lambda d: d.get_window_size()["width"] > d.get_window_size()["height"]
            )
        else:
            WebDriverWait(self.driver, 15).until(
                lambda d: d.get_window_size()["width"] < d.get_window_size()["height"]
            )
