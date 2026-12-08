"""Page Object cho màn hình Danh sách sản phẩm (ProductsPage)."""

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait

from locators import MenuLocators, ProductsLocators
from pages.base_page import BasePage


class ProductsPage(BasePage):
    """Đóng gói thao tác sắp xếp, chọn sản phẩm, thêm giỏ hàng và điều hướng từ màn PRODUCTS."""

    def wait_loaded(self, timeout: int = 45):
        self.wait_visible(ProductsLocators.SCREEN, timeout=timeout)
        return self

    def is_loaded(self) -> bool:
        return self.wait_visible(ProductsLocators.SCREEN, timeout=25).is_displayed()

    def get_visible_titles(self) -> list[str]:
        self.wait_visible(ProductsLocators.ITEM_TITLE, timeout=20)
        return [el.text.strip() for el in self.find_all(ProductsLocators.ITEM_TITLE) if el.text.strip()]

    def get_visible_prices(self) -> tuple[list[str], list[float]]:
        self.wait_visible(ProductsLocators.ITEM_PRICE, timeout=20)
        chuoi = [el.text.strip() for el in self.find_all(ProductsLocators.ITEM_PRICE) if el.text.strip()]
        so = [float(p.replace("$", "").strip()) for p in chuoi]
        return chuoi, so

    def open_sort_modal(self):
        self.click(ProductsLocators.SORT_BUTTON, timeout=20)
        return self.wait_visible(ProductsLocators.SORT_MODAL, timeout=20)

    def sort_by(self, option_text: str):
        """Mở hộp thoại sắp xếp, chọn tiêu chí và chờ danh sách cập nhật xong."""
        ten_truoc = self.get_visible_titles()[0]
        self.open_sort_modal()
        self.click(ProductsLocators.sort_option_by_text(option_text), timeout=15)
        self.wait_invisible(ProductsLocators.SORT_MODAL, timeout=15)

        def da_doi(d):
            try:
                cac_ten = d.find_elements(*ProductsLocators.ITEM_TITLE)
                return bool(cac_ten) and bool(cac_ten[0].text.strip()) and cac_ten[0].text.strip() != ten_truoc
            except StaleElementReferenceException:
                return False

        WebDriverWait(self.driver, 15).until(da_doi)

    def cancel_sort_modal(self):
        self.click(ProductsLocators.sort_option_by_text("Cancel"), timeout=10)
        self.wait_invisible(ProductsLocators.SORT_MODAL, timeout=15)

    def open_first_product_detail(self):
        """Bấm sản phẩm đầu tiên để mở màn Chi tiết sản phẩm."""
        self.click(ProductsLocators.ITEM_TITLE, timeout=20)

    def scroll_and_open_product(self, product_title: str):
        """Cuộn bằng ANDROID_UIAUTOMATOR (UiScrollable) tới đúng sản phẩm rồi bấm mở chi tiết."""
        self.click(ProductsLocators.scroll_to_product_title(product_title), timeout=25)

    def add_first_available_products(self, count: int = 1):
        """Thêm lần lượt `count` sản phẩm đầu tiên đang có nút ADD TO CART."""
        for i in range(1, count + 1):
            cac_nut = self.find_all(ProductsLocators.ADD_TO_CART_BUTTON)
            assert cac_nut, "Không tìm thấy nút ADD TO CART trên màn PRODUCTS"
            cac_nut[0].click()
            WebDriverWait(self.driver, 15).until(lambda _d, expected=str(i): self.get_cart_badge() == expected)

    def open_cart(self):
        self.click(MenuLocators.CART_BUTTON, timeout=15)

    def open_drawing(self):
        self.open_menu()
        self.click(MenuLocators.DRAWING, timeout=15)
