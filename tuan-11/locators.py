"""
Mục 6.4 (Locators) – Tập trung toàn bộ bộ định vị (locator) của ứng dụng Swag Labs Android.

Khi giao diện ứng dụng thay đổi accessibility id hay XPath, chỉ cần sửa duy nhất tại file này.
"""

from appium.webdriver.common.appiumby import AppiumBy


class LoginLocators:
    """Locator cho màn hình Đăng nhập."""

    USERNAME_INPUT = (AppiumBy.ACCESSIBILITY_ID, "test-Username")
    PASSWORD_INPUT = (AppiumBy.ACCESSIBILITY_ID, "test-Password")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-LOGIN")
    ERROR_BOX = (AppiumBy.ACCESSIBILITY_ID, "test-Error message")
    ERROR_TEXT_CHILD = (AppiumBy.XPATH, ".//android.widget.TextView")


class MenuLocators:
    """Locator cho thanh điều hướng và menu trượt dùng chung."""

    MENU_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-Menu")
    CART_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-Cart")
    CART_BADGE_TEXT = (AppiumBy.XPATH, ".//android.widget.TextView")
    ALL_ITEMS = (AppiumBy.ACCESSIBILITY_ID, "test-ALL ITEMS")
    DRAWING = (AppiumBy.ACCESSIBILITY_ID, "test-DRAWING")
    LOGOUT = (AppiumBy.ACCESSIBILITY_ID, "test-LOGOUT")
    RESET_APP_STATE = (AppiumBy.ACCESSIBILITY_ID, "test-RESET APP STATE")


class ProductsLocators:
    """Locator cho màn hình danh sách sản phẩm (PRODUCTS) và hộp thoại sắp xếp."""

    SCREEN = (AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS")
    SORT_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-Modal Selector Button")
    SORT_MODAL = (AppiumBy.ACCESSIBILITY_ID, "Selector container")
    ITEM_TITLE = (AppiumBy.ACCESSIBILITY_ID, "test-Item title")
    ITEM_PRICE = (AppiumBy.ACCESSIBILITY_ID, "test-Price")
    ADD_TO_CART_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART")
    REMOVE_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-REMOVE")

    @staticmethod
    def sort_option_by_text(label: str):
        return (AppiumBy.XPATH, f'//android.widget.TextView[@text="{label}"]')

    @staticmethod
    def scroll_to_product_title(title: str):
        return (
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiScrollable(new UiSelector().scrollable(true))'
            f'.scrollIntoView(new UiSelector().text("{title}"))',
        )


class ProductDetailLocators:
    """Locator cho màn hình Chi tiết sản phẩm."""

    PAGE = (AppiumBy.ACCESSIBILITY_ID, "test-Inventory item page")
    BACK_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-BACK TO PRODUCTS")
    DESCRIPTION_BOX = (AppiumBy.ACCESSIBILITY_ID, "test-Description")
    DESCRIPTION_TEXTS = (AppiumBy.XPATH, ".//android.widget.TextView")
    PRICE = (AppiumBy.ACCESSIBILITY_ID, "test-Price")
    ADD_TO_CART = (AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART")
    REMOVE = (AppiumBy.ACCESSIBILITY_ID, "test-REMOVE")


class DrawingLocators:
    """Locator cho màn hình vẽ (Menu -> DRAWING)."""

    SCREEN = (AppiumBy.ACCESSIBILITY_ID, "test-DRAWING-SCREEN")
    CANVAS_WEBVIEW = (AppiumBy.CLASS_NAME, "android.webkit.WebView")
    CLEAR_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-CLEAR")
    SAVE_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-SAVE")


class CartLocators:
    """Locator cho màn hình giỏ hàng (YOUR CART)."""

    CONTENT = (AppiumBy.ACCESSIBILITY_ID, "test-Cart Content")
    HEADER_TEXT = (AppiumBy.XPATH, '//android.widget.TextView[@text="YOUR CART"]')
    ITEM_ROW = (AppiumBy.ACCESSIBILITY_ID, "test-Item")
    ITEM_TITLE_REL = (
        AppiumBy.XPATH,
        './/android.view.ViewGroup[@content-desc="test-Description"]/android.widget.TextView[1]',
    )
    ITEM_PRICE_REL = (
        AppiumBy.XPATH,
        './/android.view.ViewGroup[@content-desc="test-Price"]/android.widget.TextView[1]',
    )
    ITEM_QTY_REL = (
        AppiumBy.XPATH,
        './/android.view.ViewGroup[@content-desc="test-Amount"]/android.widget.TextView[1]',
    )
    REMOVE_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-REMOVE")
    CONTINUE_SHOPPING = (AppiumBy.ACCESSIBILITY_ID, "test-CONTINUE SHOPPING")
