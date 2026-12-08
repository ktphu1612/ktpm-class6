"""Page Object cho màn hình Giỏ hàng (CartPage)."""

from selenium.webdriver.support.ui import WebDriverWait

from locators import CartLocators
from pages.base_page import BasePage


class CartPage(BasePage):
    """Đóng gói thao tác đọc danh sách, xóa sản phẩm và quay về mua sắm trên YOUR CART."""

    def wait_loaded(self, timeout: int = 20):
        self.wait_visible(CartLocators.CONTENT, timeout=timeout)
        self.wait_visible(CartLocators.HEADER_TEXT, timeout=timeout)
        return self

    def get_items(self) -> list[dict[str, str]]:
        """Đọc danh sách {ten, gia, so_luong} của mọi sản phẩm đang có trong YOUR CART."""
        ket_qua = []
        for dong in self.find_all(CartLocators.ITEM_ROW):
            ten = dong.find_element(*CartLocators.ITEM_TITLE_REL).text.strip()
            gia = dong.find_element(*CartLocators.ITEM_PRICE_REL).text.strip()
            so_luong = dong.find_element(*CartLocators.ITEM_QTY_REL).text.strip()
            ket_qua.append({"ten": ten, "gia": gia, "so_luong": so_luong})
        return ket_qua

    def remove_first_item(self):
        so_truoc = len(self.find_all(CartLocators.ITEM_ROW))
        cac_nut = self.find_all(CartLocators.REMOVE_BUTTON)
        assert cac_nut, "Không có nút REMOVE trong YOUR CART"
        cac_nut[0].click()
        WebDriverWait(self.driver, 15).until(
            lambda _d: len(self.find_all(CartLocators.ITEM_ROW)) == so_truoc - 1
        )

    def continue_shopping(self):
        if not self.find_all(CartLocators.CONTINUE_SHOPPING):
            self.scroll_down(percent=0.8)
        self.click(CartLocators.CONTINUE_SHOPPING, timeout=15)
