"""Page Object cho màn hình Đăng nhập (LoginPage)."""

from elements import BasePageElement
from locators import LoginLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Đóng gói thao tác và kiểm tra trên màn hình Login của Swag Labs."""

    # Áp dụng mục 6.3 Page elements: gán và đọc ô nhập qua descriptor
    username = BasePageElement(LoginLocators.USERNAME_INPUT)
    password = BasePageElement(LoginLocators.PASSWORD_INPUT)

    def is_loaded(self, timeout: int = 25) -> bool:
        return self.wait_visible(LoginLocators.USERNAME_INPUT, timeout=timeout).is_displayed()

    def login(self, ten_dang_nhap: str, mat_khau: str = ""):
        """Điền tên đăng nhập, mật khẩu (nếu có) và bấm LOGIN."""
        self.username = ten_dang_nhap
        self.password = mat_khau
        self.hide_keyboard_safe()
        self.click(LoginLocators.LOGIN_BUTTON)

    def get_error_message(self) -> str:
        """Đọc thông báo lỗi từ TextView con bên trong khung đỏ test-Error message."""
        khung_loi = self.wait_visible(LoginLocators.ERROR_BOX, timeout=20)
        return khung_loi.find_element(*LoginLocators.ERROR_TEXT_CHILD).text.strip()
