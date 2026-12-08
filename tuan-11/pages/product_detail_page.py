"""Page Object cho màn hình Chi tiết sản phẩm (ProductDetailPage)."""

from selenium.webdriver.support.ui import WebDriverWait

from locators import ProductDetailLocators
from pages.base_page import BasePage


class ProductDetailPage(BasePage):
    """Đóng gói thao tác đọc tên/giá, cuộn tìm nút ADD TO CART và quay lại danh sách."""

    def wait_loaded(self, timeout: int = 20):
        self.wait_visible(ProductDetailLocators.PAGE, timeout=timeout)
        self.wait_visible(ProductDetailLocators.BACK_BUTTON, timeout=timeout)
        return self

    def get_title_and_price(self) -> tuple[str, str]:
        khung = self.wait_visible(ProductDetailLocators.DESCRIPTION_BOX, timeout=20)
        ten = khung.find_elements(*ProductDetailLocators.DESCRIPTION_TEXTS)[0].text.strip()
        if not self.find_all(ProductDetailLocators.PRICE):
            self.scroll_down(percent=0.5)
        gia = self.wait_visible(ProductDetailLocators.PRICE, timeout=15).text.strip()
        return ten, gia

    def scroll_to_add_to_cart_and_click(self):
        for _ in range(3):
            if self.find_all(ProductDetailLocators.ADD_TO_CART):
                break
            self.scroll_down(percent=0.8)
        self.click(ProductDetailLocators.ADD_TO_CART, timeout=15)
        self.wait_visible(ProductDetailLocators.REMOVE, timeout=15)
        WebDriverWait(self.driver, 15).until(lambda _d: self.get_cart_badge() == "1")

    def get_back_button(self):
        return self.wait_visible(ProductDetailLocators.BACK_BUTTON, timeout=15)
