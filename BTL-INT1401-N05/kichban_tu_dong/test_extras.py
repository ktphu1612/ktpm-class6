"""N05 • KBA-13: đánh giá, WebView và vị trí trên Android 14."""

import json
import os
import subprocess
import time
from datetime import datetime
from pathlib import Path

import pytest
from appium.webdriver.common.appiumby import AppiumBy as By
from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.support.ui import WebDriverWait


PKG = "com.saucelabs.mydemoapp.android"
OUT = Path(os.getenv("EVIDENCE_DIR", "ketqua"))
LOCATION_PERMISSIONS = (
    "android.permission.ACCESS_FINE_LOCATION",
    "android.permission.ACCESS_COARSE_LOCATION",
)


def _adb(serial, *args, check=True):
    result = subprocess.run(
        ["adb", "-s", serial, "shell", *args],
        capture_output=True,
        check=check,
        text=True,
    )
    return result.stdout.strip()


def _reset_location_permissions(serial):
    for permission in LOCATION_PERMISSIONS:
        _adb(serial, "pm", "revoke", PKG, permission, check=False)
        _adb(
            serial, "pm", "clear-permission-flags", PKG, permission,
            "user-set", "user-fixed", check=False,
        )


class Extras:
    def __init__(self, driver):
        self.d = driver
        self.wait = WebDriverWait(
            driver,
            12,
            poll_frequency=0.25,
            ignored_exceptions=(NoSuchElementException, StaleElementReferenceException),
        )
        OUT.mkdir(parents=True, exist_ok=True)

    def id(self, key):
        return self.wait.until(
            lambda d: d.find_element(By.ID, PKG + ":id/" + key)
        )

    def text(self, value):
        return self.wait.until(
            lambda d: d.find_element(By.XPATH, f'//*[@text="{value}"]')
        )

    def tap_text(self, value):
        self.text(value).click()

    def close_rating_dialog_if_open(self):
        buttons = self.d.find_elements(By.ID, PKG + ":id/closeBt")
        if buttons and buttons[0].is_displayed():
            buttons[0].click()

    def reset_to_catalog(self):
        self.d.activate_app(PKG)
        self.close_rating_dialog_if_open()
        products = self.d.find_elements(By.ID, PKG + ":id/productRV")
        if products and products[0].is_displayed():
            return
        try:
            self.open_menu()
            self.tap_text("Catalog")
            self.wait.until(lambda d: d.find_element(By.ID, PKG + ":id/productRV"))
        except Exception:
            self.d.terminate_app(PKG)
            self.d.activate_app(PKG)
            self.wait.until(lambda d: d.find_element(By.ID, PKG + ":id/productRV"))

    def open_menu(self):
        menu = self.d.find_elements(By.ID, PKG + ":id/menuRV")
        if menu and menu[0].is_displayed():
            return
        self.id("menuIV").click()
        self.wait.until(lambda d: d.find_element(By.ID, PKG + ":id/menuRV"))

    def open_backpack_detail(self):
        self.reset_to_catalog()
        self.wait.until(lambda d: d.find_element(By.ID, PKG + ":id/productRV"))
        self.id("productIV").click()
        self.wait.until(lambda d: d.find_element(By.ID, PKG + ":id/rattingLL"))

    def open_webview(self):
        self.reset_to_catalog()
        self.open_menu()
        self.tap_text("WebView")
        self.wait.until(lambda d: d.find_element(By.ID, PKG + ":id/urlET"))

    def open_geo_location(self):
        self.reset_to_catalog()
        self.open_menu()
        self.tap_text("Geo Location")
        self.wait.until(
            lambda d: d.find_elements(By.ID, PKG + ":id/startBtn")
            or d.find_elements(By.ID, "com.android.permissioncontroller:id/permission_deny_button")
            or d.find_elements(By.ID, "com.android.permissioncontroller:id/permission_allow_one_time_button")
        )

    def save(self, code, actual, passed, extra=None):
        suffix = code
        screenshot = OUT / f"{suffix}.png"
        attempt = 2
        while screenshot.exists():
            screenshot = OUT / f"{suffix}-{attempt:02}.png"
            attempt += 1
        saved = self.d.save_screenshot(str(screenshot))
        row = {
            "code": code,
            "time": datetime.now().isoformat(timespec="seconds"),
            "actual": actual,
            "passed": passed,
            "screenshot": str(screenshot),
        }
        if extra:
            row.update(extra)
        screenshot.with_suffix(".json").write_text(
            json.dumps(row, ensure_ascii=False, indent=2), encoding="utf8"
        )
        assert saved, f"Không lưu được ảnh {screenshot}"
        return row

    def record_pass(self, code, actual, extra=None):
        row = self.save(code, actual, True, extra)
        assert row["passed"]


def _grant_dialog(d, values, button_ids=(), timeout=8):
    def _find(drv):
        for btn_id in button_ids:
            els = drv.find_elements(By.ID, btn_id)
            if els and els[0].is_displayed():
                return els[0]
        for value in values:
            els = drv.find_elements(By.XPATH, f'//*[@text="{value}" or @text="{value.upper()}"]')
            if els and els[0].is_displayed():
                return els[0]
        return False

    try:
        btn = WebDriverWait(d, timeout, poll_frequency=0.25).until(_find)
        try:
            label = btn.text
        except StaleElementReferenceException:
            label = ""
        btn.click()
        return label or (button_ids[0] if button_ids else values[0])
    except TimeoutException as exc:
        raise AssertionError("Không tìm thấy nút cấp quyền Android") from exc


def _choose_geo_dialog(c, values, button_ids=None):
    """Click permission dialog if already open on Geo Location, else tap startBtn first."""
    try:
        return _grant_dialog(c.d, values, button_ids=button_ids, timeout=3)
    except AssertionError:
        c.id("startBtn").click()
        return _grant_dialog(c.d, values, button_ids=button_ids, timeout=8)


def _webview_result(d):
    validation_error = d.find_elements(By.ID, PKG + ":id/urlErrorTV")
    if validation_error and validation_error[0].is_displayed():
        return "validation", validation_error[0].text

    page_error = d.find_elements(By.ID, PKG + ":id/errorCL")
    if page_error and page_error[0].is_displayed():
        labels = ("errorTV", "domainTV", "errorCodeTV", "errorNameTV")
        details = [
            d.find_element(By.ID, PKG + ":id/" + label).text
            for label in labels
        ]
        return "network", " | ".join(text for text in details if text)

    alert_message = d.find_elements(By.ID, "android:id/message")
    if alert_message and alert_message[0].is_displayed():
        return "network", alert_message[0].text

    if "this domain is for use in documentation examples" in d.page_source.lower():
        return "loaded", "example.com documentation content is visible"
    return False


def _require_google_apis_avd(c, code):
    serial = os.environ["ANDROID_SERIAL"]
    api_level = _adb(serial, "getprop", "ro.build.version.sdk")
    is_emulator = _adb(serial, "getprop", "ro.kernel.qemu")
    gms = _adb(serial, "pm", "path", "com.google.android.gms", check=False)
    if api_level != "34" or is_emulator != "1" or not gms:
        details = (
            f"API={api_level}; emulator={is_emulator}; "
            f"Google Play Services={'present' if gms else 'absent'}"
        )
        c.save(code, f"Bị chặn: cần AVD Android 14 Google APIs; {details}", False,
               {"blocked": True, "environment": details})
        pytest.skip(f"TC cần AVD Android 14 Google APIs; thiết bị hiện tại: {details}")


@pytest.mark.parametrize("stars,code", [(1, "TC-54"), (5, "TC-55")])
def test_rating_stars(driver, stars, code):
    # Arrange
    c = Extras(driver)
    c.open_backpack_detail()

    # Act
    c.id(f"start{stars}IV").click()
    thank_you = c.wait.until(
        lambda d: d.find_element(By.ID, PKG + ":id/sortTV").text
    )
    c.save(code, thank_you, thank_you == "Thank you for submitting your review!")

    # Assert
    assert thank_you == "Thank you for submitting your review!"
    c.id("closeBt").click()


def test_rating_close(driver):
    # Arrange
    c = Extras(driver)
    c.open_backpack_detail()
    c.id("start1IV").click()
    c.wait.until(lambda d: d.find_element(By.ID, PKG + ":id/sortTV"))

    # Act
    c.id("closeBt").click()
    c.wait.until(lambda d: d.find_element(By.ID, PKG + ":id/rattingLL"))
    detail_visible = c.wait.until(
        lambda d: d.find_element(By.ID, PKG + ":id/rattingLL").is_displayed()
    )
    c.save("TC-56", "Đã đóng hộp thoại; khu vực đánh giá còn hiển thị", detail_visible)

    # Assert
    assert detail_visible


@pytest.mark.parametrize(
    "url,code",
    [("", "TC-57"), ("http://example.com", "TC-58"),
     ("https://example.com", "TC-59")],
)
def test_webview_url(driver, url, code):
    # Arrange
    c = Extras(driver)
    c.open_webview()

    # Act
    field = c.id("urlET")
    field.clear()
    if url:
        field.send_keys(url)
    c.id("goBtn").click()

    try:
        result, actual = c.wait.until(_webview_result)
    except TimeoutException:
        result, actual = _webview_result(driver) or ("unknown", "Không có kết quả WebView")

    if result == "network":
        c.save(code, actual, False, {"blocked": True, "reason": "Lỗi tải URL trong WebView"})
        dismiss = driver.find_elements(By.ID, "android:id/button1")
        if dismiss and dismiss[0].is_displayed():
            dismiss[0].click()
        pytest.skip(f"Không xác minh được URL do lỗi mạng: {actual}")

    if url in ("", "http://example.com"):
        passed = result == "validation" and "https" in actual.lower()
        c.save(code, actual, passed)

        # Assert
        assert passed, f"HTTP/URL rỗng không bị từ chối đúng cách: {result}: {actual}"
    else:
        passed = result == "loaded"
        c.save(code, actual, passed)

        # Assert
        assert passed, f"Trang HTTPS không hiển thị nội dung: {result}: {actual}"


def test_location_permission_denied(driver):
    # Arrange
    c = Extras(driver)
    serial = os.environ["ANDROID_SERIAL"]
    _reset_location_permissions(serial)
    permission_details = _adb(serial, "dumpsys", "package", PKG)
    already_granted = [
        permission
        for permission in LOCATION_PERMISSIONS
        if f"{permission}: granted=true" in permission_details
    ]
    if already_granted:
        c.save(
            "TC-60",
            f"Bị chặn: quyền vị trí đã được cấp trước ({', '.join(already_granted)})",
            False,
            {"blocked": True, "granted_permissions": already_granted},
        )
        pytest.skip("Không có hộp thoại xin quyền vì quyền vị trí đã được cấp")

    deny_texts = ["DON'T ALLOW", "Don't allow", "Don’t allow", "DENY", "Deny", "Từ chối"]
    deny_ids = (
        "com.android.permissioncontroller:id/permission_deny_button",
        "com.android.permissioncontroller:id/permission_deny_and_dont_ask_again_button",
    )
    try:
        c.open_geo_location()

        # Act
        choice = _choose_geo_dialog(c, deny_texts, button_ids=deny_ids)
        try:
            if c.d.is_keyboard_shown():
                c.d.hide_keyboard()
        except Exception:
            pass
        state = _adb(serial, "dumpsys", "package", PKG)
        denied = all(f"{p}: granted=false" in state for p in LOCATION_PERMISSIONS)
        c.save(
            "TC-60",
            f"Đã chọn {choice}. Android từ chối cả hai quyền={denied}",
            denied,
            {"permission": "denied"},
        )

        # Assert
        assert choice and denied, "Không xác nhận được trạng thái từ chối quyền"
    finally:
        for btn_id in deny_ids:
            els = driver.find_elements(By.ID, btn_id)
            if els and els[0].is_displayed():
                els[0].click()
                break
        c.reset_to_catalog()


@pytest.mark.skipif(
    not os.getenv("ANDROID_SERIAL"),
    reason="Thiếu Android SERIAL",
)
def test_location_grant_once_on_google_apis(driver):
    # Arrange
    c = Extras(driver)
    _require_google_apis_avd(c, "TC-61")
    _reset_location_permissions(os.environ["ANDROID_SERIAL"])
    c.open_geo_location()

    # Act
    choice = _choose_geo_dialog(
        c,
        ["ONLY THIS TIME", "Only this time", "CHỈ LẦN NÀY", "Chỉ lần này"],
        button_ids=["com.android.permissioncontroller:id/permission_allow_one_time_button"],
    )
    if c.id("startBtn").is_enabled():
        c.id("startBtn").click()
    subprocess.run(
        ["adb", "-s", os.environ["ANDROID_SERIAL"], "emu", "geo", "fix", "-122.084", "37.4219983"],
        check=False, capture_output=True, text=True,
    )

    latitude = c.wait.until(
        lambda d: d.find_element(By.ID, PKG + ":id/latitudeTV").text
    )
    longitude = c.wait.until(
        lambda d: d.find_element(By.ID, PKG + ":id/longitudeTV").text
    )
    permission_state = _adb(os.environ["ANDROID_SERIAL"], "dumpsys", "package", PKG)
    once = any("ONE_TIME" in line and "granted=true" in line
               and any(p in line for p in LOCATION_PERMISSIONS)
               for line in permission_state.splitlines())
    c.save(
        "TC-61",
        f"Cấp quyền={choice}, ONE_TIME={once}; latitude={latitude}; longitude={longitude}",
        bool(once and latitude and longitude),
        {"permission": choice, "latitude": latitude, "longitude": longitude},
    )

    # Assert
    assert once and latitude and longitude


@pytest.mark.skipif(
    not os.getenv("ANDROID_SERIAL"),
    reason="Thiếu Android SERIAL",
)
def test_location_stop_then_restart(driver):
    # Arrange
    c = Extras(driver)
    _require_google_apis_avd(c, "TC-62")
    serial = os.environ["ANDROID_SERIAL"]
    for perm in reversed(LOCATION_PERMISSIONS):
        _adb(serial, "pm", "grant", PKG, perm)
    c.open_geo_location()

    def move(lat):
        result = subprocess.run(
            ["adb", "-s", serial, "emu", "geo", "fix", "-122.084", str(lat)],
            check=True, capture_output=True, text=True,
        )
        assert "OK" in result.stdout, result.stdout

    def near(lat):
        try:
            return abs(float(c.id("latitudeTV").text.replace(",", ".")) - lat) < 0.0002
        except ValueError:
            return False

    def track(lat):
        # LocationFragment requests setNumUpdates(1), which a cached fix can consume before adb geo fix lands.
        if c.id("startBtn").is_enabled():
            c.id("startBtn").click()
        move(lat)
        try:
            WebDriverWait(driver, 5, poll_frequency=0.25).until(lambda _: near(lat))
            return True
        except TimeoutException:
            if c.id("startBtn").is_enabled():
                c.id("startBtn").click()
            move(round(lat + 0.00001, 7))
            try:
                c.wait.until(lambda _: near(lat))
                return True
            except TimeoutException:
                return False

    initial, changed = 37.4219983, 37.4319983
    try:
        # Act
        assert track(initial), "Không nhận được tọa độ A ban đầu"
        c.id("stopBtn").click()
        move(changed)
        frozen = True
        for _ in range(4):
            time.sleep(0.5)
            frozen = frozen and near(initial)
        resumed = track(changed)
        c.save("TC-62", f"Stop giữ A trong 2 s={frozen}, Start nhận B={resumed}",
               frozen and resumed, {"A": initial, "B": changed})

        # Assert
        assert frozen and resumed
    finally:
        move(initial)


def test_location_permission_grant(driver):
    # Arrange
    c = Extras(driver)
    _require_google_apis_avd(c, "TC-71")
    serial = os.environ["ANDROID_SERIAL"]
    permission_details = _adb(serial, "dumpsys", "package", PKG)
    fixed_permissions = [
        permission
        for permission in LOCATION_PERMISSIONS
        if any(
            permission in line
            and "granted=false" in line
            and "USER_FIXED" in line
            for line in permission_details.splitlines()
        )
    ]
    if fixed_permissions:
        c.save(
            "TC-71",
            f"Bị chặn: quyền vị trí bị khóa cố định ({', '.join(fixed_permissions)})",
            False,
            {
                "blocked": True,
                "reason": "USER_FIXED",
                "fixed_permissions": fixed_permissions,
            },
        )
        pytest.skip("Quyền vị trí bị khóa USER_FIXED; không thể thực hiện hộp thoại cấp quyền")
    c.open_geo_location()

    # Act
    already_granted = [
        permission
        for permission in LOCATION_PERMISSIONS
        if f"{permission}: granted=true" in permission_details
    ]
    choice = "Đã được cấp trước"
    if not already_granted:
        choice = _choose_geo_dialog(
            c,
            [
                "WHILE USING THE APP",
                "While using the app",
                "ALLOW",
                "Allow",
                "ONLY THIS TIME",
                "Only this time",
                "CHO PHÉP",
                "Cho phép",
            ],
        )
    if c.id("startBtn").is_enabled():
        c.id("startBtn").click()

    permission_details = _adb(serial, "dumpsys", "package", PKG)
    granted_permissions = [
        permission
        for permission in LOCATION_PERMISSIONS
        if f"{permission}: granted=true" in permission_details
    ]
    latitude = c.wait.until(
        lambda d: d.find_element(By.ID, PKG + ":id/latitudeTV").text
    )
    longitude = c.wait.until(
        lambda d: d.find_element(By.ID, PKG + ":id/longitudeTV").text
    )

    c.save(
        "TC-71",
        f"Đã chấp quyền vị trí; lựa chọn={choice}; latitude={latitude}; longitude={longitude}",
        bool(granted_permissions and latitude and longitude),
        {
            "permission": "granted",
            "choice": choice,
            "granted_permissions": granted_permissions,
            "latitude": latitude,
            "longitude": longitude,
        },
    )

    # Assert
    assert granted_permissions
    assert latitude
    assert longitude
