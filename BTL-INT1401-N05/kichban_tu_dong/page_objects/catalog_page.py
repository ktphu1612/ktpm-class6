from appium.webdriver.common.appiumby import AppiumBy

from .base_page import BasePage


class CatalogPage(BasePage):
    PRODUCT_LIST = "productRV"
    PRODUCT_TITLE = "titleTV"
    PRODUCT_CARDS = "productIV"
    SORT_BUTTON = "sortIV"
    SORT_DIALOG = "sortTV"

    def wait_until_loaded(self):
        return self.wait_for_id(self.PRODUCT_LIST)

    def first_product_title(self):
        return self.text_of(self.PRODUCT_TITLE)

    def open_product(self, index=0):
        self.wait.until(
            lambda _: len(
                self.driver.find_elements(
                    AppiumBy.ID, self.by_id(self.PRODUCT_CARDS)
                )
            ) > index
        )
        self.driver.find_elements(
            AppiumBy.ID, self.by_id(self.PRODUCT_CARDS)
        )[index].click()

    def open_sort_options(self):
        self.click_id(self.SORT_BUTTON)
        return self.wait_for_id(self.SORT_DIALOG)

    def choose_sort(self, option):
        self.open_sort_options()
        self.wait.until(
            lambda _: self.driver.find_element(
                AppiumBy.XPATH, f'//*[@text="{option}"]'
            )
        ).click()


class ProductDetailPage(BasePage):
    RATING_AREA = "rattingLL"
    ADD_TO_CART_BUTTON = "cartBt"
    INCREASE_QUANTITY = "plusIV"
    DECREASE_QUANTITY = "minusIV"

    def wait_until_loaded(self):
        return self.wait_for_id(self.RATING_AREA)

    def choose_color(self, color_accessibility_label):
        self.driver.find_element(
            AppiumBy.ACCESSIBILITY_ID, color_accessibility_label
        ).click()

    def change_quantity(self, delta):
        control = self.INCREASE_QUANTITY if delta > 0 else self.DECREASE_QUANTITY
        for _ in range(abs(delta)):
            self.click_id(control)

    def add_to_cart(self):
        self.click_id(self.ADD_TO_CART_BUTTON)
