"""
Mục 6.3 (Page elements) – Descriptor chuẩn theo tài liệu selenium-python.

Cho phép đọc/gán giá trị ô nhập liệu trực tiếp như thuộc tính của Page Object
(ví dụ: login_page.username = "standard_user"), tự động chờ phần tử hiển thị trước khi nhập.
"""

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePageElement:
    """Lớp descriptor đại diện cho một ô nhập liệu trên màn hình ứng dụng."""

    def __init__(self, locator, timeout: int = 25):
        self.locator = locator
        self.timeout = timeout

    def __set__(self, obj, value: str):
        driver = obj.driver
        element = WebDriverWait(driver, self.timeout).until(
            EC.visibility_of_element_located(self.locator)
        )
        element.clear()
        if value:
            element.send_keys(value)

    def __get__(self, obj, owner):
        if obj is None:
            return self
        driver = obj.driver
        element = WebDriverWait(driver, self.timeout).until(
            EC.visibility_of_element_located(self.locator)
        )
        return element.text
