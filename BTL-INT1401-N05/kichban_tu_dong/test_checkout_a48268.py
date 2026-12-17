"""N05 • A48268 (Đinh Văn Thanh) • Kiểm thử Giao hàng, Thanh toán, Xác nhận đơn (YC-25..30)."""
import json
import os
import time
from datetime import datetime
from decimal import Decimal
from pathlib import Path
import pytest
from appium.webdriver.common.appiumby import AppiumBy as By
from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException,
    WebDriverException,
)
from selenium.webdriver.support.ui import WebDriverWait

PKG = "com.saucelabs.mydemoapp.android"
OUT = Path(os.getenv("EVIDENCE_DIR", "ketqua"))


class CheckoutFlow:
    def __init__(self, driver):
        self.d = driver
        OUT.mkdir(parents=True, exist_ok=True)
        self.wait = WebDriverWait(
            driver,
            30,
            poll_frequency=0.25,
            ignored_exceptions=(NoSuchElementException, StaleElementReferenceException, WebDriverException),
        )

    def at(self, key):
        return self.wait.until(lambda d: d.find_element(By.ID, f"{PKG}:id/{key}"))

    def tap(self, key):
        try:
            self.at(key).click()
        except StaleElementReferenceException:
            self.at(key).click()

    def visible(self, key):
        try:
            els = self.d.find_elements(By.ID, f"{PKG}:id/{key}")
            return bool(els and els[0].is_displayed())
        except StaleElementReferenceException:
            return False

    def text_of(self, key):
        return self.at(key).text.strip()

    def _swipe(self, direction, percent=0.8):
        size = self.d.get_window_size()
        w, h = size["width"], size["height"]
        self.d.execute_script("mobile: swipeGesture", {
            "left": int(w * 0.1),
            "top": int(h * 0.30),
            "width": int(w * 0.8),
            "height": int(h * 0.40),
            "direction": direction,
            "percent": percent,
        })

    def scroll_down(self, percent=0.8):
        self._swipe("up", percent)

    def scroll_up(self, percent=0.8):
        self._swipe("down", percent)

    def scroll_to_id(self, key):
        if self.visible(key):
            return
        try:
            self.d.find_element(
                By.ANDROID_UIAUTOMATOR,
                f'new UiScrollable(new UiSelector().resourceId("{PKG}:id/checkoutSV"))'
                f'.scrollIntoView(new UiSelector().resourceId("{PKG}:id/{key}"))',
            )
        except Exception:
            self.scroll_down(0.6)

    def fill(self, key, value, scroll=False):
        if scroll and not self.visible(key):
            self.scroll_down(0.6)
        el = self.at(key)
        el.clear()
        el.send_keys(value)
        try:
            if self.d.is_keyboard_shown():
                self.d.hide_keyboard()
        except Exception:
            pass

    def record(self, code, start, actual, ok, extra_png=None):
        elapsed = round(time.monotonic() - start, 3)
        if not self.d.save_screenshot(str(OUT / f"{code}.png")):
            raise OSError(f"Không lưu được ảnh {code}")
        if extra_png and not self.d.save_screenshot(str(OUT / extra_png)):
            raise OSError(f"Không lưu được ảnh {extra_png}")
        row = dict(
            code=code,
            time=datetime.now().isoformat(timespec="seconds"),
            seconds=elapsed,
            actual=actual,
            passed=ok,
        )
        (OUT / f"{code}.json").write_text(json.dumps(row, ensure_ascii=False), encoding="utf8")
        return row

    def open_menu(self):
        if not self.visible("menuRV"):
            self.tap("menuIV")
        self.wait.until(lambda d: d.find_elements(By.ID, f"{PKG}:id/itemTV"))

    def logout_if_needed(self):
        self.open_menu()
        logout_items = self.d.find_elements(By.XPATH, '//*[@text="Log Out"]')
        if logout_items:
            logout_items[0].click()
            self.wait.until(lambda d: d.find_element(By.ID, "android:id/button1")).click()
            self.at("loginBtn")
            self.open_menu()
        catalog_items = self.d.find_elements(By.XPATH, '//*[@text="Catalog"]')
        if catalog_items:
            catalog_items[0].click()
        else:
            self.d.back()
        self.at("productRV")

    def empty_cart_if_needed(self):
        if not self.d.find_elements(By.ID, f"{PKG}:id/cartTV"):
            return
        self.tap("cartRL")
        self.wait.until(
            lambda d: d.find_elements(By.ID, f"{PKG}:id/removeBt")
            or d.find_elements(By.ID, f"{PKG}:id/shoppingBt")
        )
        while self.d.find_elements(By.ID, f"{PKG}:id/removeBt"):
            self.tap("removeBt")
            time.sleep(0.3)
        self.tap("shoppingBt")
        self.at("productRV")

    def fresh_start(self):
        try:
            if self.d.current_package == PKG:
                if not self.visible("productRV"):
                    WebDriverWait(
                        self.d,
                        15,
                        poll_frequency=0.25,
                        ignored_exceptions=(NoSuchElementException, StaleElementReferenceException, WebDriverException),
                    ).until(
                        lambda d: (
                            bool(d.find_elements(By.ID, f"{PKG}:id/productRV"))
                            and bool(d.find_elements(By.ID, f"{PKG}:id/titleTV"))
                        )
                        or bool(d.find_elements(By.ID, f"{PKG}:id/menuIV"))
                    )
                if not self.visible("productRV") and self.visible("menuIV"):
                    self.open_menu()
                    catalog_items = self.d.find_elements(By.XPATH, '//*[@text="Catalog"]')
                    if catalog_items:
                        catalog_items[0].click()
                    else:
                        self.d.back()
                    self.at("productRV")
                if self.visible("productRV"):
                    self.wait.until(lambda d: d.find_elements(By.ID, f"{PKG}:id/titleTV"))
                    self.logout_if_needed()
                    titles = [el.text.strip() for el in self.d.find_elements(By.ID, f"{PKG}:id/titleTV")]
                    if titles and titles[0] != "Sauce Labs Backpack":
                        self.tap("sortIV")
                        self.wait.until(lambda d: d.find_element(By.XPATH, '//*[@text="Name - Ascending"]')).click()
                        self.at("productRV")
                    self.empty_cart_if_needed()
                    return
        except Exception:
            pass
        for btn_id in ("android:id/aerr_close", "android:id/button1"):
            try:
                btns = self.d.find_elements(By.ID, btn_id)
                if btns:
                    btns[0].click()
                    time.sleep(0.3)
            except WebDriverException:
                pass
        self.d.terminate_app(PKG)
        time.sleep(0.8)
        self.d.activate_app(PKG)
        time.sleep(5.0)
        WebDriverWait(
            self.d,
            45,
            poll_frequency=0.5,
            ignored_exceptions=(NoSuchElementException, StaleElementReferenceException, WebDriverException),
        ).until(
            lambda d: bool(d.find_elements(By.ID, f"{PKG}:id/productRV"))
            and bool(d.find_elements(By.ID, f"{PKG}:id/titleTV"))
        )
        self.logout_if_needed()
        self.empty_cart_if_needed()

    def login_and_go_to_shipping(self, qty=1):
        self.tap("menuIV")
        self.wait.until(lambda d: d.find_element(By.XPATH, '//*[@text="Log In"]')).click()
        self.tap("username1TV")
        self.tap("loginBtn")
        self.at("productRV")
        self.tap("productIV")
        self.scroll_down(0.85)
        for _ in range(max(0, qty - 1)):
            self.tap("plusIV")
        self.tap("cartBt")
        self.at("cartTV")
        self.tap("cartRL")
        self.tap("cartBt")
        self.wait.until(lambda d: self.text_of("enterShippingAddressTV") == "Enter a shipping address")


def test_checkout_a48268(driver):
    """KBA-12 • Kiểm thử luồng Giao hàng, Thanh toán, Xác nhận đơn (TC-45..48, TC-50..53)."""
    # Arrange
    flow = CheckoutFlow(driver)
    shipping_partial = dict(
        fullNameET="Dinh Van Thanh",
        address1ET="12 Demo Street",
        cityET="Hanoi",
        countryET="Vietnam",
    )
    valid_card = dict(
        nameET="Dinh Van Thanh",
        cardNumberET="4111111111111111",
        expirationDateET="1230",
        securityCodeET="123",
    )
    flow.fresh_start()
    flow.login_and_go_to_shipping()

    # Act
    # TC-45: Để trống cả 5 trường địa chỉ bắt buộc -> báo lỗi toàn bộ trường bắt buộc.
    start = time.monotonic()
    flow.scroll_down(0.8)
    flow.tap("paymentBtn")
    err_zip = flow.visible("zipErrorTV")
    err_country = flow.visible("countryErrorTV")
    flow.scroll_up(0.8)
    stayed_shipping = flow.visible("enterShippingAddressTV")
    err_name = flow.visible("fullNameErrorTV")
    err_addr1 = flow.visible("address1ErrorTV")
    err_city = flow.visible("cityErrorTV")
    ok_45 = stayed_shipping and all((err_name, err_addr1, err_city, err_zip, err_country))
    tc45 = flow.record(
        "TC-45", start,
        f"Giữ màn địa chỉ={stayed_shipping}, 5 lỗi={err_name},{err_addr1},{err_city},{err_zip},{err_country}",
        ok_45,
    )

    # TC-46: Thiếu Zip Code (4/5 trường) -> chỉ báo lỗi Zip Code.
    start = time.monotonic()
    flow.fill("fullNameET", shipping_partial["fullNameET"])
    flow.fill("address1ET", shipping_partial["address1ET"])
    flow.fill("cityET", shipping_partial["cityET"])
    flow.fill("countryET", shipping_partial["countryET"], scroll=True)
    flow.scroll_down(0.6)
    flow.tap("paymentBtn")
    zip_err_46 = flow.visible("zipErrorTV")
    zip_msg_46 = flow.text_of("zipErrorTV") if zip_err_46 else ""
    flow.scroll_up(0.8)
    stayed_46 = flow.visible("enterShippingAddressTV")
    name_err_gone = not flow.visible("fullNameErrorTV")
    ok_46 = stayed_46 and zip_err_46 and ("zip" in zip_msg_46.lower()) and name_err_gone
    tc46 = flow.record(
        "TC-46", start,
        f"Giữ màn địa chỉ={stayed_46}, lỗi Zip='{zip_msg_46}', ẩn lỗi tên={name_err_gone}",
        ok_46,
    )

    # TC-47: Điền Zip=10000, bỏ trống Address Line 2 và State/Region -> sang màn thanh toán.
    start = time.monotonic()
    flow.fill("zipET", "10000", scroll=True)
    flow.scroll_down(0.6)
    flow.tap("paymentBtn")
    on_payment = flow.wait.until(
        lambda d: flow.text_of("enterPaymentMethodTV") == "Enter a payment method"
    )
    flow.scroll_to_id("billingAddressCB")
    billing_default = flow.at("billingAddressCB").get_attribute("checked") == "true"
    tc47 = flow.record(
        "TC-47", start,
        f"Chuyển tới màn Enter a payment method={on_payment}, billing checked={billing_default}",
        bool(on_payment and billing_default),
    )

    flow.scroll_up(0.8)
    # TC-48: Để trống 4 trường thẻ -> báo lỗi trên cả 4 trường (lưu ý cardNumber dùng cardNumberErrorIV).
    start = time.monotonic()
    flow.scroll_down(0.6)
    flow.tap("paymentBtn")
    flow.scroll_up(0.8)
    stayed_48 = flow.visible("enterPaymentMethodTV")
    err_cname = flow.visible("nameErrorTV")
    err_cnum_iv = flow.visible("cardNumberErrorIV")
    err_cexp = flow.visible("expirationDateErrorTV")
    err_ccvv = flow.visible("securityCodeErrorTV")
    ok_48 = stayed_48 and all((err_cname, err_cnum_iv, err_cexp, err_ccvv))
    tc48 = flow.record(
        "TC-48", start,
        f"Giữ màn thẻ={stayed_48}, 4 cảnh báo lỗi={err_cname},{err_cnum_iv},{err_cexp},{err_ccvv}",
        ok_48,
    )

    # TC-50: Nhập thẻ thử hợp lệ (12/30, CVV 123) -> sang Review your order.
    start = time.monotonic()
    flow.fill("nameET", valid_card["nameET"])
    flow.fill("cardNumberET", valid_card["cardNumberET"])
    flow.fill("expirationDateET", valid_card["expirationDateET"])
    flow.fill("securityCodeET", valid_card["securityCodeET"])
    flow.scroll_down(0.6)
    flow.tap("paymentBtn")
    on_review = flow.wait.until(
        lambda d: flow.text_of("enterShippingAddressTV") == "Review your order"
    )
    btn_place = flow.text_of("paymentBtn")
    tc50 = flow.record(
        "TC-50", start,
        f"Mở Review your order={on_review}, nút='{btn_place}'",
        bool(on_review) and btn_place == "Place Order",
    )

    # TC-51: Đối chiếu phí DHL $5.99 và tổng $35.98 trên Review your order.
    start = time.monotonic()
    flow.scroll_to_id("dhlTV")
    dhl_label = flow.text_of("dhlTV")
    dhl_fee = flow.text_of("amountTV").replace(" ", "")
    items_label = flow.text_of("itemNumberTV")
    total_text = flow.text_of("totalAmountTV")
    total_val = Decimal(total_text.replace("$", "").strip())
    ok_51 = (
        dhl_label == "DHL Standard Delivery"
        and dhl_fee == "$5.99"
        and items_label == "1 Items"
        and total_val == Decimal("35.98")
    )
    tc51 = flow.record(
        "TC-51", start,
        f"{dhl_label} {dhl_fee}, {items_label}, tổng {total_text}",
        ok_51,
    )

    # TC-52: Đối chiếu địa chỉ giao hàng và thẻ hiển thị trên Review your order.
    start = time.monotonic()
    flow.scroll_to_id("fullNameTV")
    rev_name = flow.text_of("fullNameTV")
    rev_addr = flow.text_of("addressTV")
    rev_city = flow.text_of("cityTV")
    rev_country = flow.text_of("countryTV")
    flow.scroll_to_id("billingAddressTV")
    rev_holder = flow.text_of("cardHolderTV")
    rev_card = flow.text_of("cardNumberTV")
    rev_exp = flow.text_of("expirationDateTV")
    rev_bill = flow.text_of("billingAddressTV")
    ok_52 = (
        rev_name == shipping_partial["fullNameET"]
        and rev_addr == shipping_partial["address1ET"]
        and shipping_partial["cityET"] in rev_city
        and shipping_partial["countryET"] in rev_country
        and "10000" in rev_country
        and rev_holder == valid_card["nameET"]
        and valid_card["cardNumberET"] in rev_card.replace(" ", "")
        and "12/30" in rev_exp
        and rev_bill == "Billing address is the same as shipping address"
    )
    tc52 = flow.record(
        "TC-52", start,
        f"Địa chỉ={rev_name} | {rev_addr} | {rev_city} | {rev_country}; Thẻ={rev_holder} | {rev_exp}",
        ok_52,
    )

    # TC-53: Place Order -> Checkout Complete -> Continue Shopping -> Products, giỏ trống.
    start = time.monotonic()
    flow.tap("paymentBtn")
    complete_title = flow.text_of("completeTV")
    thank_you = flow.text_of("thankYouTV")
    tc53_capture = flow.record(
        "TC-53", start,
        f"{complete_title} | {thank_you}",
        complete_title == "Checkout Complete" and thank_you == "Thank you for your order",
    )
    flow.tap("shoopingBt")
    catalog_title = flow.text_of("productTV")
    cart_empty = not driver.find_elements(By.ID, f"{PKG}:id/cartTV")
    flow.logout_if_needed()

    # Assert
    for res in (tc45, tc46, tc47, tc48, tc50, tc51, tc52, tc53_capture):
        assert res["passed"], f"{res['code']} • {res['actual']}"
    assert catalog_title == "Products"
    assert cart_empty


class UnexpectedReview(AssertionError):
    """Đã tới Review dù dữ liệu thử không hợp lệ theo giả định của nhóm."""


@pytest.mark.xfail(
    reason="BUG-A48268-01: CheckoutFragment chỉ kiểm tra chuỗi rỗng ở expirationDateET, cho qua hạn 13/20; chờ xác nhận YC-27",
    raises=UnexpectedReview,
    strict=True,
)
def test_invalid_expiry_a48268(driver):
    """TC-49 / BUG-A48268-01 • Nhập ngày hết hạn 13/20 ở bước thanh toán."""
    # Arrange
    flow = CheckoutFlow(driver)
    flow.fresh_start()
    flow.login_and_go_to_shipping()
    for key, val in (
        ("fullNameET", "Dinh Van Thanh"),
        ("address1ET", "12 Demo Street"),
        ("cityET", "Hanoi"),
        ("zipET", "10000"),
        ("countryET", "Vietnam"),
    ):
        flow.fill(key, val, scroll=True)
    flow.scroll_down(0.6)
    flow.tap("paymentBtn")
    flow.wait.until(lambda d: flow.text_of("enterPaymentMethodTV") == "Enter a payment method")

    # Act
    start = time.monotonic()
    flow.fill("nameET", "Dinh Van Thanh")
    flow.fill("cardNumberET", "4111111111111111")
    flow.fill("expirationDateET", "1320")
    flow.fill("securityCodeET", "123")
    flow.scroll_down(0.6)
    flow.tap("paymentBtn")
    flow.wait.until(
        lambda d: flow.visible("enterPaymentMethodTV")
        or (flow.visible("enterShippingAddressTV") and flow.text_of("enterShippingAddressTV") == "Review your order")
    )
    stayed_on_payment = flow.visible("enterPaymentMethodTV")
    on_review = (
        not stayed_on_payment
        and flow.visible("enterShippingAddressTV")
        and flow.text_of("enterShippingAddressTV") == "Review your order"
    )
    if on_review:
        flow.scroll_to_id("expirationDateTV")
        observed = f"Vẫn mở Review your order với '{flow.text_of('expirationDateTV')}'"
    elif stayed_on_payment:
        observed = "Đã chặn tại Enter a payment method"
    else:
        observed = "Chuyển màn hình không mong đợi"
    tc49 = flow.record("TC-49", start, observed, stayed_on_payment, extra_png="BUG-A48268-01.png")
    flow.logout_if_needed()

    # Assert
    if on_review:
        raise UnexpectedReview(tc49["actual"])
    assert stayed_on_payment, f"TC-49 • BUG-A48268-01: {tc49['actual']}"


def test_checkout_extended_a48268(driver):
    """KBA-12 mở rộng • Kiểm thử khoảng trắng, biên 7 trường, Billing Address riêng và đơn 2 món (TC-63..65, TC-67)."""
    # Arrange
    flow = CheckoutFlow(driver)
    flow.fresh_start()
    flow.login_and_go_to_shipping(qty=2)

    # Act
    # TC-63: Nhập toàn khoảng trắng ở địa chỉ -> .trim() vẫn báo lỗi.
    start = time.monotonic()
    flow.fill("fullNameET", "   ")
    flow.fill("address1ET", "   ")
    flow.fill("cityET", "   ")
    flow.fill("zipET", "10000", scroll=True)
    flow.fill("countryET", "Vietnam", scroll=True)
    flow.scroll_down(0.6)
    flow.tap("paymentBtn")
    flow.scroll_up(0.8)
    stayed_63 = flow.visible("enterShippingAddressTV")
    err_63 = all((
        flow.visible("fullNameErrorTV"),
        flow.visible("address1ErrorTV"),
        flow.visible("cityErrorTV"),
    ))
    tc63 = flow.record(
        "TC-63", start,
        f"Giữ màn địa chỉ={stayed_63}, báo lỗi khoảng trắng 3 trường={err_63}",
        stayed_63 and err_63,
    )

    # TC-64: Điền đủ 7 trường địa chỉ gồm Address Line 2 và State/Region -> sang màn thanh toán.
    start = time.monotonic()
    flow.fill("fullNameET", "Dinh Van Thanh")
    flow.fill("address1ET", "12 Demo Street")
    flow.fill("address2ET", "Floor 5")
    flow.fill("cityET", "Hanoi")
    flow.fill("stateET", "Dong Da")
    flow.fill("zipET", "10000", scroll=True)
    flow.fill("countryET", "Vietnam", scroll=True)
    flow.scroll_down(0.6)
    flow.tap("paymentBtn")
    on_payment_64 = flow.wait.until(
        lambda d: flow.text_of("enterPaymentMethodTV") == "Enter a payment method"
    )
    tc64 = flow.record(
        "TC-64", start,
        f"Đủ 7/7 trường chuyển tới Enter a payment method={bool(on_payment_64)}",
        bool(on_payment_64),
    )

    # TC-65: Bỏ tích Billing Address giống giao hàng và để trống -> báo lỗi 5 trường Billing Address.
    start = time.monotonic()
    flow.fill("nameET", "Dinh Van Thanh")
    flow.fill("cardNumberET", "4111111111111111")
    flow.fill("expirationDateET", "1230")
    flow.fill("securityCodeET", "123")
    flow.scroll_to_id("billingAddressCB")
    flow.tap("billingAddressCB")
    flow.scroll_to_id("paymentBtn")
    flow.tap("paymentBtn")
    flow.scroll_to_id("fullNameErrorTV")
    err_fn = flow.visible("fullNameErrorTV")
    flow.scroll_to_id("address1ErrorTV")
    err_a1 = flow.visible("address1ErrorTV")
    flow.scroll_to_id("cityErrorTV")
    err_ct = flow.visible("cityErrorTV")
    err_top = err_fn and err_a1 and err_ct
    flow.scroll_to_id("zipErrorTV")
    err_bottom = flow.visible("zipErrorTV") and flow.visible("countryErrorTV")
    for _ in range(4):
        if flow.visible("enterPaymentMethodTV"):
            break
        flow.scroll_up(0.85)
    stayed_65 = flow.visible("enterPaymentMethodTV")
    tc65 = flow.record(
        "TC-65", start,
        f"Giữ màn thẻ={stayed_65}, lỗi Billing trên={err_top}, dưới={err_bottom}",
        stayed_65 and err_top and err_bottom,
    )

    # Tích lại Billing Address giống giao hàng và sang Review để chạy TC-67.
    flow.scroll_to_id("billingAddressCB")
    flow.tap("billingAddressCB")
    flow.scroll_down(0.6)
    flow.tap("paymentBtn")
    flow.wait.until(
        lambda d: flow.visible("enterShippingAddressTV") and flow.text_of("enterShippingAddressTV") == "Review your order"
    )

    # TC-67: Đối chiếu đơn 2 Backpack ($59.98 + $5.99 = $65.97) và State/Region trên Review.
    start = time.monotonic()
    flow.scroll_to_id("cityTV")
    rev_city_state = flow.text_of("cityTV")
    flow.scroll_to_id("dhlTV")
    items_67 = flow.text_of("itemNumberTV")
    fee_67 = flow.text_of("amountTV").replace(" ", "")
    total_67 = flow.text_of("totalAmountTV")
    total_dec_67 = Decimal(total_67.replace("$", "").strip())
    ok_67 = (
        items_67 == "2 Items"
        and fee_67 == "$5.99"
        and total_dec_67 == Decimal("65.97")
        and "Hanoi" in rev_city_state
        and "Dong Da" in rev_city_state
    )
    tc67 = flow.record(
        "TC-67", start,
        f"{items_67}, phí {fee_67}, tổng {total_67}, city='{rev_city_state}'",
        ok_67,
    )
    flow.tap("paymentBtn")
    flow.text_of("completeTV")
    flow.tap("shoopingBt")
    flow.wait.until(lambda d: flow.text_of("productTV") == "Products")
    flow.logout_if_needed()

    # Assert
    for res in (tc63, tc64, tc65, tc67):
        assert res["passed"], f"{res['code']} • {res['actual']}"


@pytest.mark.xfail(
    reason="BUG-A48268-01: CheckoutFragment chấp nhận ngày hết hạn quá hạn 01/20; biên CVV maxLength=3 đạt; chờ xác nhận YC-27",
    raises=UnexpectedReview,
    strict=True,
)
def test_expired_card_and_cvv_boundary_a48268(driver):
    """TC-66 • Kiểm tra biên CVV 4 chữ số (maxLength=3) và thẻ hết hạn 01/20."""
    # Arrange
    flow = CheckoutFlow(driver)
    flow.fresh_start()
    flow.login_and_go_to_shipping(qty=1)
    for key, val in (
        ("fullNameET", "Dinh Van Thanh"),
        ("address1ET", "12 Demo Street"),
        ("cityET", "Hanoi"),
        ("zipET", "10000"),
        ("countryET", "Vietnam"),
    ):
        flow.fill(key, val, scroll=True)
    flow.scroll_down(0.6)
    flow.tap("paymentBtn")
    flow.wait.until(lambda d: flow.text_of("enterPaymentMethodTV") == "Enter a payment method")

    # Act
    start = time.monotonic()
    flow.fill("nameET", "Dinh Van Thanh")
    flow.fill("cardNumberET", "4111111111111111")
    flow.fill("expirationDateET", "0120")
    flow.fill("securityCodeET", "1234")
    cvv_actual = flow.text_of("securityCodeET")
    exp_actual = flow.text_of("expirationDateET")
    flow.scroll_down(0.6)
    flow.tap("paymentBtn")
    flow.wait.until(
        lambda d: flow.visible("enterPaymentMethodTV")
        or (flow.visible("enterShippingAddressTV") and flow.text_of("enterShippingAddressTV") == "Review your order")
    )
    stayed_on_payment = flow.visible("enterPaymentMethodTV")
    on_review = (
        not stayed_on_payment
        and flow.visible("enterShippingAddressTV")
        and flow.text_of("enterShippingAddressTV") == "Review your order"
    )
    rev_exp = ""
    if on_review:
        flow.scroll_to_id("expirationDateTV")
        rev_exp = flow.text_of("expirationDateTV")
    observed = f"CVV nhập '1234' còn '{cvv_actual}', hạn nhập '{exp_actual}', mở Review với '{rev_exp}'"
    tc66 = flow.record("TC-66", start, observed, cvv_actual == "123" and stayed_on_payment)
    flow.logout_if_needed()

    # Assert
    assert cvv_actual == "123", f"CVV không bị giới hạn 3 chữ số: {cvv_actual}"
    if on_review:
        raise UnexpectedReview(tc66["actual"])
    assert stayed_on_payment, f"TC-66 • BUG-A48268-01: {tc66['actual']}"


def test_checkout_bva_multi_product_a48268(driver):
    """KBA-12 mở rộng • Biên tháng hết hạn 00/30, 01/30 (TC-68) và đơn 2 loại sản phẩm khác nhau (TC-70)."""
    # Arrange
    flow = CheckoutFlow(driver)
    flow.fresh_start()
    flow.tap("menuIV")
    flow.wait.until(lambda d: d.find_element(By.XPATH, '//*[@text="Log In"]')).click()
    flow.tap("username1TV")
    flow.tap("loginBtn")
    flow.at("productRV")

    flow.wait.until(lambda d: len(d.find_elements(By.ID, f"{PKG}:id/productIV")) >= 3)
    titles = [el.text.strip() for el in driver.find_elements(By.ID, f"{PKG}:id/titleTV")]
    backpack_idx = titles.index("Sauce Labs Backpack")
    driver.find_elements(By.ID, f"{PKG}:id/productIV")[backpack_idx].click()
    flow.wait.until(lambda d: not flow.visible("productRV") and flow.visible("priceTV"))
    flow.scroll_down(0.85)
    flow.tap("cartBt")
    flow.wait.until(lambda d: flow.text_of("cartTV") == "1")

    flow.tap("menuIV")
    flow.wait.until(lambda d: d.find_element(By.XPATH, '//*[@text="Catalog"]')).click()
    flow.at("productRV")

    flow.tap("sortIV")
    flow.wait.until(lambda d: d.find_element(By.XPATH, '//*[@text="Price - Ascending"]')).click()
    flow.wait.until(
        lambda d: len(d.find_elements(By.ID, f"{PKG}:id/titleTV")) >= 1
        and d.find_elements(By.ID, f"{PKG}:id/titleTV")[0].text.strip() == "Sauce Labs Onesie"
    )
    driver.find_elements(By.ID, f"{PKG}:id/productIV")[0].click()
    flow.wait.until(lambda d: not flow.visible("productRV") and flow.visible("priceTV"))
    flow.scroll_down(0.85)
    flow.tap("cartBt")
    flow.wait.until(lambda d: flow.text_of("cartTV") == "2")

    flow.tap("cartRL")
    flow.tap("cartBt")
    flow.wait.until(lambda d: flow.text_of("enterShippingAddressTV") == "Enter a shipping address")
    for key, val in (
        ("fullNameET", "Dinh Van Thanh"),
        ("address1ET", "12 Demo Street"),
        ("cityET", "Hanoi"),
        ("zipET", "10000"),
        ("countryET", "Vietnam"),
    ):
        flow.fill(key, val, scroll=True)
    flow.scroll_down(0.6)
    flow.tap("paymentBtn")
    flow.wait.until(lambda d: flow.text_of("enterPaymentMethodTV") == "Enter a payment method")

    # Act
    # TC-68: Kiểm tra biên dưới tháng hết hạn: 00/30 bị chặn định dạng, 01/30 (đúng mốc) hợp lệ.
    start = time.monotonic()
    flow.fill("nameET", "Dinh Van Thanh")
    flow.fill("cardNumberET", "4111111111111111")
    flow.fill("securityCodeET", "123")
    flow.fill("expirationDateET", "0030")
    exp_00 = flow.text_of("expirationDateET")
    flow.fill("expirationDateET", "0130")
    exp_01 = flow.text_of("expirationDateET")
    flow.scroll_down(0.6)
    flow.tap("paymentBtn")
    flow.wait.until(
        lambda d: flow.visible("enterShippingAddressTV") and flow.text_of("enterShippingAddressTV") == "Review your order"
    )
    flow.scroll_to_id("expirationDateTV")
    rev_exp_68 = flow.text_of("expirationDateTV")
    ok_68 = (not exp_00.startswith("00")) and exp_01 == "01/30" and rev_exp_68 == "Exp: 01/30"
    tc68 = flow.record(
        "TC-68", start,
        f"Nhập '0030' thành '{exp_00}', nhập '0130' thành '{exp_01}', Review='{rev_exp_68}'",
        ok_68,
    )

    # TC-70: Đối chiếu đơn gồm 2 loại sản phẩm khác nhau (Backpack $29.99 + Onesie $7.99 + DHL $5.99 = $43.97).
    start = time.monotonic()
    flow.scroll_to_id("dhlTV")
    items_70 = flow.text_of("itemNumberTV")
    fee_70 = flow.text_of("amountTV").replace(" ", "")
    total_70 = flow.text_of("totalAmountTV")
    total_dec_70 = Decimal(total_70.replace("$", "").strip())
    ok_70 = items_70 == "2 Items" and fee_70 == "$5.99" and total_dec_70 == Decimal("43.97")
    tc70 = flow.record(
        "TC-70", start,
        f"2 loại SP (Backpack + Onesie): {items_70}, phí {fee_70}, tổng {total_70}",
        ok_70,
    )

    flow.tap("paymentBtn")
    flow.text_of("completeTV")
    flow.tap("shoopingBt")
    flow.wait.until(lambda d: flow.text_of("productTV") == "Products")
    flow.logout_if_needed()

    # Assert
    assert tc68["passed"], f"TC-68 • {tc68['actual']}"
    assert tc70["passed"], f"TC-70 • {tc70['actual']}"


@pytest.mark.xfail(
    reason="BUG-A48268-02: CheckoutFragment chỉ kiểm tra chuỗi rỗng ở securityCodeET, chấp nhận CVV 2 chữ số '12'; chờ xác nhận YC-27",
    raises=UnexpectedReview,
    strict=True,
)
def test_short_cvv_boundary_a48268(driver):
    """TC-69 / BUG-A48268-02 • Biên dưới Security Code 2 chữ số ('12')."""
    # Arrange
    flow = CheckoutFlow(driver)
    flow.fresh_start()
    flow.login_and_go_to_shipping(qty=1)
    for key, val in (
        ("fullNameET", "Dinh Van Thanh"),
        ("address1ET", "12 Demo Street"),
        ("cityET", "Hanoi"),
        ("zipET", "10000"),
        ("countryET", "Vietnam"),
    ):
        flow.fill(key, val, scroll=True)
    flow.scroll_down(0.6)
    flow.tap("paymentBtn")
    flow.wait.until(lambda d: flow.text_of("enterPaymentMethodTV") == "Enter a payment method")

    # Act
    start = time.monotonic()
    flow.fill("nameET", "Dinh Van Thanh")
    flow.fill("cardNumberET", "4111111111111111")
    flow.fill("expirationDateET", "1230")
    flow.fill("securityCodeET", "12")
    cvv_typed = flow.text_of("securityCodeET")
    flow.scroll_down(0.6)
    flow.tap("paymentBtn")
    flow.wait.until(
        lambda d: flow.visible("enterPaymentMethodTV")
        or (flow.visible("enterShippingAddressTV") and flow.text_of("enterShippingAddressTV") == "Review your order")
    )
    stayed_on_payment = flow.visible("enterPaymentMethodTV")
    on_review = (
        not stayed_on_payment
        and flow.visible("enterShippingAddressTV")
        and flow.text_of("enterShippingAddressTV") == "Review your order"
    )
    if on_review:
        flow.scroll_to_id("cardHolderTV")
    observed = f"Độ dài CVV thực nhập={len(cvv_typed)}, mở Review your order={on_review}"
    tc69 = flow.record(
        "TC-69", start, observed, stayed_on_payment, extra_png="BUG-A48268-02.png",
    )
    flow.logout_if_needed()

    # Assert
    assert cvv_typed == "12", f"Giá trị CVV thực nhập không khớp: {cvv_typed}"
    if on_review:
        raise UnexpectedReview(tc69["actual"])
    assert stayed_on_payment, f"TC-69 • BUG-A48268-02: {tc69['actual']}"
