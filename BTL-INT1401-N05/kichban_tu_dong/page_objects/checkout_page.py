from .base_page import BasePage


class CheckoutPage(BasePage):
    def fill_fields(self, fields):
        for resource_id, value in fields.items():
            field = self.wait_for_id(resource_id)
            field.send_keys(value)
            if self.driver.is_keyboard_shown():
                self.driver.hide_keyboard()

    def submit(self):
        self.click_id("paymentBtn")

    def fill_field(self, resource_id, value):
        field = self.wait_for_id(resource_id)
        field.clear()
        field.send_keys(value)
        try:
            if self.driver.is_keyboard_shown():
                self.driver.hide_keyboard()
        except Exception:
            pass
