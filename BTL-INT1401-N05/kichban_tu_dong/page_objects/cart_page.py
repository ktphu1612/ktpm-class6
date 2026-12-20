from .base_page import BasePage


class CartPage(BasePage):
    CART_BADGE = "cartTV"
    OPEN_CART = "cartRL"
    QUANTITY = "noTV"
    INCREASE_QUANTITY = "plusIV"
    DECREASE_QUANTITY = "minusIV"
    REMOVE_ITEM = "removeBt"
    EMPTY_TITLE = "noItemTitleTV"
    CONTINUE_SHOPPING = "shoppingBt"

    def open(self):
        self.click_id(self.OPEN_CART)

    def change_quantity(self, delta):
        control = self.INCREASE_QUANTITY if delta > 0 else self.DECREASE_QUANTITY
        for _ in range(abs(delta)):
            self.click_id(control)

    def remove_item(self):
        self.click_id(self.REMOVE_ITEM)

    def continue_shopping(self):
        self.click_id(self.CONTINUE_SHOPPING)
