"""N05 • Kiểm thử cụm Sản phẩm: Danh mục, Sắp xếp, Chi tiết.

Bùi Anh Minh (A48942) — KBA-11, TC-36 đến TC-44.
Dùng chung fixture `driver` (phạm vi session) từ conftest.py.
Mỗi bài tự dựng trạng thái và đưa danh mục về mặc định A–Z sau khi chạy.
"""
from datetime import datetime
from decimal import Decimal
import json
import subprocess
import os
from pathlib import Path
import re
import time
import xml.etree.ElementTree as ET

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
BOUNDS_RE = re.compile(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]")


def parse_price(text):
    return Decimal(text.replace("$", "").strip())


def parse_bounds(bounds_str):
    m = BOUNDS_RE.match(bounds_str or "")
    if not m:
        return None
    return tuple(int(v) for v in m.groups())


class Catalog:
    """Bọc thao tác Danh mục, Sắp xếp, Chi tiết cho cụm Sản phẩm (YC-19..24)."""

    def __init__(self, driver):
        self.d = driver
        self.wait = WebDriverWait(
            driver,
            30,
            poll_frequency=0.25,
            ignored_exceptions=(
                NoSuchElementException,
                StaleElementReferenceException,
                WebDriverException,
            ),
        )
        OUT.mkdir(parents=True, exist_ok=True)

    def at(self, key):
        return self.wait.until(lambda d: d.find_element(By.ID, f"{PKG}:id/{key}"))

    def tap(self, key):
        try:
            self.at(key).click()
        except StaleElementReferenceException:
            self.at(key).click()

    def text_of(self, key):
        return self.at(key).text.strip()

    def swipe(self, direction, percent=0.85):
        size = self.d.get_window_size()
        w, h = size["width"], size["height"]
        self.d.execute_script("mobile: swipeGesture", {
            "left": int(w * 0.1),
            "top": int(h * 0.22),
            "width": int(w * 0.8),
            "height": int(h * 0.62),
            "direction": direction,
            "percent": percent,
        })

    def dismiss_crash_dialog(self):
        """Đóng hộp thoại crash hệ thống Android nếu xuất hiện."""
        for rid in ("android:id/aerr_close", "android:id/button1"):
            btns = self.d.find_elements(By.ID, rid)
            if btns:
                btns[0].click()
                time.sleep(0.4)
                return True
        return False

    def reset_catalog_az(self):
        """Đưa ứng dụng về màn Products mặc định A–Z, giỏ rỗng."""
        self.dismiss_crash_dialog()
        try:
            if self.d.current_package == PKG:
                if self.d.find_elements(By.ID, f"{PKG}:id/sortTV"):
                    self.d.back()
                    time.sleep(0.3)
                if (
                    self.d.find_elements(By.ID, f"{PKG}:id/productRV")
                    and not self.d.find_elements(By.ID, f"{PKG}:id/cartTV")
                ):
                    cards, _ = self.visible_cards()
                    if cards and cards[0] == ("Sauce Labs Backpack", "$ 29.99"):
                        return
                    self.select_sort("Name - Ascending")
                    cards, _ = self.visible_cards()
                    if cards and cards[0] == ("Sauce Labs Backpack", "$ 29.99"):
                        return
        except Exception:
            pass
        self.d.terminate_app(PKG)
        time.sleep(0.8)
        self.d.activate_app(PKG)
        time.sleep(2.5)
        self.wait.until(
            lambda d: d.find_elements(By.ID, f"{PKG}:id/productRV")
            and d.find_elements(By.ID, f"{PKG}:id/titleTV")
        )
        time.sleep(0.4)

    def visible_cards(self):
        """Đọc các cặp (tên, giá) đang hiển thị trên lưới Products từ page_source."""
        root = ET.fromstring(self.d.page_source)
        titles = [
            n.attrib.get("text", "").strip()
            for n in root.iter()
            if n.attrib.get("resource-id") == f"{PKG}:id/titleTV"
        ]
        prices = [
            n.attrib.get("text", "").strip()
            for n in root.iter()
            if n.attrib.get("resource-id") == f"{PKG}:id/priceTV"
        ]
        footer = [
            n.attrib.get("text", "").strip()
            for n in root.iter()
            if "Rights Reserved" in n.attrib.get("text", "")
        ]
        return list(zip(titles, prices)), (footer[0] if footer else "")

    def collect_all_cards(self, max_swipes=16):
        """Cuộn từ đầu tới cuối danh mục, gom toàn bộ thẻ theo đúng thứ tự xuất hiện."""
        collected = []
        seen = set()
        footer = ""
        stale_swipes = 0
        for _ in range(max_swipes):
            cards, found_footer = self.visible_cards()
            added = 0
            for card in cards:
                if card not in seen:
                    seen.add(card)
                    collected.append(card)
                    added += 1
            if found_footer:
                footer = found_footer
                break
            if added == 0:
                stale_swipes += 1
                if stale_swipes >= 2:
                    break
            else:
                stale_swipes = 0
            self.swipe("up", 0.85)
            time.sleep(0.35)
        return collected, footer

    def open_sort_dialog(self):
        self.tap("sortIV")
        self.wait.until(lambda d: d.find_element(By.ID, f"{PKG}:id/sortTV"))
        time.sleep(0.3)
        root = ET.fromstring(self.d.page_source)
        options = [
            n.attrib.get("text", "").strip()
            for n in root.iter()
            if n.attrib.get("text", "").strip() in (
                "Name - Ascending",
                "Name - Descending",
                "Price - Ascending",
                "Price - Descending",
            )
        ]
        return options

    def select_sort(self, option_text):
        self.open_sort_dialog()
        self.wait.until(
            lambda d: d.find_element(By.XPATH, f'//*[@text="{option_text}"]')
        ).click()
        self.wait.until(lambda d: not d.find_elements(By.ID, f"{PKG}:id/sortTV"))
        time.sleep(0.4)

    def open_product_at(self, index):
        self.wait.until(lambda d: len(d.find_elements(By.ID, f"{PKG}:id/productIV")) > index)
        self.d.find_elements(By.ID, f"{PKG}:id/productIV")[index].click()
        self.wait.until(
            lambda d: not d.find_elements(By.ID, f"{PKG}:id/productRV")
            and d.find_elements(By.ID, f"{PKG}:id/priceTV")
        )
        time.sleep(0.4)

    def selected_color_desc(self):
        """Xác định màu đang được vòng `aroundIV` đánh dấu trên trang chi tiết."""
        root = ET.fromstring(self.d.page_source)
        around_box = None
        colors = []
        for n in root.iter():
            rid = n.attrib.get("resource-id", "")
            cd = n.attrib.get("content-desc", "")
            box = parse_bounds(n.attrib.get("bounds", ""))
            if rid == f"{PKG}:id/aroundIV" and box:
                around_box = box
            elif rid == f"{PKG}:id/colorIV" and cd and box:
                colors.append((cd, box))
        if not around_box:
            return ""
        ax1, ay1, ax2, ay2 = around_box
        acx, acy = (ax1 + ax2) / 2, (ay1 + ay2) / 2
        best_desc = ""
        best_dist = float("inf")
        for cd, (x1, y1, x2, y2) in colors:
            cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
            dist = abs(cx - acx) + abs(cy - acy)
            if dist < best_dist:
                best_dist = dist
                best_desc = cd
        return best_desc if best_dist <= 30 else ""

    def screenshot(self, name):
        path = OUT / f"{name}.png"
        if not self.d.save_screenshot(str(path)):
            raise OSError(f"Không lưu được ảnh {path}")
        return str(path)

    def record(self, code, start, actual, ok, capture=True, extra_png=None):
        elapsed = round(time.monotonic() - start, 3)
        if capture:
            self.screenshot(f"{code}")
        if extra_png:
            self.screenshot(extra_png)
        row = dict(
            code=code,
            time=datetime.now().isoformat(timespec="seconds"),
            seconds=elapsed,
            actual=actual,
            passed=ok,
            image=(OUT / f"{code}.png").as_posix(),
        )
        (OUT / f"{code}.json").write_text(
            json.dumps(row, ensure_ascii=False), encoding="utf8"
        )
        return row


# ======================= TC-36 — Mở danh mục =======================
def test_catalog_default_list(driver):
    """TC-36 • Mở danh mục mặc định A–Z, kiểm tra tiêu đề, thẻ đầu và giá hợp lệ."""
    # Arrange
    c = Catalog(driver)
    c.reset_catalog_az()

    # Act
    start = time.monotonic()
    heading = c.text_of("productTV")
    cards, _ = c.visible_cards()
    prices_ok = all(parse_price(p) > 0 for _, p in cards)
    ok = (
        heading == "Products"
        and len(cards) >= 2
        and cards[0] == ("Sauce Labs Backpack", "$ 29.99")
        and all(bool(t) for t, _ in cards)
        and prices_ok
    )
    row = c.record(
        "TC-36", start,
        f"Tiêu đề={heading!r}; hiển thị {len(cards)} thẻ đầu={cards}",
        ok,
    )

    # Assert
    assert row["passed"], f"TC-36 • {row['actual']}"


# ======================= TC-37 — Cuộn tới cuối danh mục =======================
def test_catalog_scroll_to_bottom(driver):
    """TC-37 • Cuộn từ đầu tới cuối danh mục, kiểm tra phần tử đầu/cuối và chân trang."""
    # Arrange
    c = Catalog(driver)
    c.reset_catalog_az()

    # Act
    start = time.monotonic()
    cards, footer = c.collect_all_cards()
    ok = (
        len(cards) >= 6
        and bool(footer)
        and cards[0][0] == "Sauce Labs Backpack"
        and all(bool(t) and parse_price(p) > 0 for t, p in cards)
    )
    row = c.record(
        "TC-37", start,
        f"Tổng {len(cards)} thẻ; đầu={cards[0]}; cuối={cards[-1]}; footer={footer!r}",
        ok,
    )

    # Assert
    assert row["passed"], f"TC-37 • {row['actual']}"


# ======================= TC-38 — Mở đúng thẻ thứ hai =======================
class CatalogCrash(AssertionError):
    """Chỉ dùng khi log của tiến trình hiện tại khớp BUG-02."""


@pytest.mark.xfail(
    raises=CatalogCrash,
    reason="BUG-A48942-01: chạm thẻ 2 (Sauce Labs Backpack (green)) gây NullPointerException tại ProductCatalogFragment.java:156",
    strict=True,
)
def test_catalog_open_second_card(driver):
    """TC-38 • Chạm thẻ sản phẩm thứ hai ở danh mục mở đúng trang chi tiết của thẻ đó."""
    # Arrange
    c = Catalog(driver)
    c.reset_catalog_az()
    cards, _ = c.visible_cards()
    assert len(cards) >= 2, f"Cần ít nhất 2 thẻ hiển thị; hiện có {cards}"
    expected_title, expected_price = cards[1]
    assert expected_title == "Sauce Labs Backpack (green)"
    adb = ["adb", "-s", os.environ["ANDROID_SERIAL"]]
    pid = subprocess.check_output(adb + ["shell", "pidof", PKG], text=True).strip().split()[0]
    c.screenshot("TC-38-before")
    known_crash = False

    # Act
    start = time.monotonic()
    try:
        c.wait.until(lambda d: len(d.find_elements(By.ID, f"{PKG}:id/productIV")) > 1)
        c.d.find_elements(By.ID, f"{PKG}:id/productIV")[1].click()
        WebDriverWait(
            driver,
            8,
            poll_frequency=0.25,
            ignored_exceptions=(
                NoSuchElementException,
                StaleElementReferenceException,
                WebDriverException,
            ),
        ).until(
            lambda d: (
                not d.find_elements(By.ID, f"{PKG}:id/productRV")
                and bool(d.find_elements(By.ID, f"{PKG}:id/priceTV"))
            )
            or d.current_package != PKG
            or bool(d.find_elements(By.ID, "android:id/aerr_close"))
            or bool(d.find_elements(By.ID, "android:id/message"))
        )
        time.sleep(0.5)
        if c.d.current_package == PKG and c.d.find_elements(By.ID, f"{PKG}:id/productTV"):
            detail_title = c.text_of("productTV")
            detail_price = c.text_of("priceTV")
            ok = detail_title == expected_title and detail_price == expected_price
            actual = (
                f"Thẻ 2=({expected_title}, {expected_price}); "
                f"chi tiết=({detail_title}, {detail_price})"
            )
            row = c.record("TC-38", start, actual, ok)
        else:
            pkg_now = c.d.current_package
            log = subprocess.check_output(
                adb + ["logcat", "-d", "-b", "crash", "--pid=" + pid],
                encoding="utf-8", errors="replace"
            )
            known_crash = all(x in log for x in (
                "Process: " + PKG, "NullPointerException", "ProductCatalogFragment.java:156"
            ))
            (OUT / "TC-38-crash.txt").write_text(log, encoding="utf8")
            actual = f"Thẻ 2 ({expected_title}), package={pkg_now}, khớp BUG-02={known_crash}"
            row = c.record("TC-38", start, actual, False, extra_png="BUG-A48942-01")
    finally:
        c.dismiss_crash_dialog()
        c.reset_catalog_az()

    # Assert
    if known_crash:
        raise CatalogCrash(row["actual"])
    assert row["passed"], f"TC-38 • {row['actual']}"


# ======================= TC-39 — Tên tăng và giảm =======================
def test_sort_name_asc_desc(driver):
    """TC-39 • Hộp thoại Sort by đủ 4 lựa chọn; sắp xếp Name Z–A rồi quay về A–Z."""
    # Arrange
    c = Catalog(driver)
    c.reset_catalog_az()
    expected_options = [
        "Name - Ascending",
        "Name - Descending",
        "Price - Ascending",
        "Price - Descending",
    ]

    # Act
    start = time.monotonic()
    options = c.open_sort_dialog()
    c.screenshot("TC-39-dialog")
    c.wait.until(
        lambda d: d.find_element(By.XPATH, '//*[@text="Name - Descending"]')
    ).click()
    c.wait.until(lambda d: not d.find_elements(By.ID, f"{PKG}:id/sortTV"))
    time.sleep(0.4)
    desc_cards, _ = c.visible_cards()
    desc_titles = [t for t, _ in desc_cards]
    c.screenshot("TC-39-desc")

    c.select_sort("Name - Ascending")
    asc_cards, _ = c.visible_cards()
    asc_titles = [t for t, _ in asc_cards]

    ok = (
        options == expected_options
        and len(desc_titles) >= 2
        and desc_titles[0].lower() >= desc_titles[1].lower()
        and desc_titles[0].startswith("Test.")
        and len(asc_titles) >= 2
        and asc_titles[0] == "Sauce Labs Backpack"
        and asc_titles[0].lower() <= asc_titles[1].lower()
    )
    row = c.record(
        "TC-39", start,
        f"4 tùy chọn={options}; Z–A đầu={desc_titles[:2]}; A–Z đầu={asc_titles[:2]}",
        ok,
    )

    # Assert
    assert row["passed"], f"TC-39 • {row['actual']}"


# ======================= TC-40 — Giá tăng có hai mức bằng nhau =======================
def test_sort_price_asc_with_ties(driver):
    """TC-40 • Xếp Price - Ascending toàn danh mục, kiểm tra đơn điệu không giảm và mức giá trùng."""
    # Arrange
    c = Catalog(driver)
    c.reset_catalog_az()

    # Act
    start = time.monotonic()
    c.select_sort("Price - Ascending")
    top_cards, _ = c.visible_cards()
    c.screenshot("TC-40")
    all_cards, _ = c.collect_all_cards()
    prices = [parse_price(p) for _, p in all_cards]
    non_decreasing = all(prices[i] <= prices[i + 1] for i in range(len(prices) - 1))
    has_equal_adjacent = any(prices[i] == prices[i + 1] for i in range(len(prices) - 1))
    ok = (
        len(all_cards) >= 6
        and top_cards[0] == ("Sauce Labs Onesie", "$ 7.99")
        and top_cards[1] == ("Sauce Labs Bike Light", "$ 9.99")
        and non_decreasing
        and has_equal_adjacent
    )
    row = c.record(
        "TC-40", start,
        f"Tổng {len(all_cards)} thẻ; 2 thẻ đầu={top_cards[:2]}; cuối={all_cards[-1]}; "
        f"đơn điệu tăng={non_decreasing}; có mức trùng={has_equal_adjacent}",
        ok,
        capture=False,
    )

    # Assert
    assert row["passed"], f"TC-40 • {row['actual']}"


# ======================= TC-41 — Giá giảm =======================
def test_sort_price_desc(driver):
    """TC-41 • Xếp Price - Descending toàn danh mục, kiểm tra đơn điệu không tăng từ $49.99 xuống $7.99."""
    # Arrange
    c = Catalog(driver)
    c.reset_catalog_az()

    # Act
    start = time.monotonic()
    c.select_sort("Price - Descending")
    top_cards, _ = c.visible_cards()
    c.screenshot("TC-41")
    all_cards, _ = c.collect_all_cards()
    prices = [parse_price(p) for _, p in all_cards]
    non_increasing = all(prices[i] >= prices[i + 1] for i in range(len(prices) - 1))
    ok = (
        len(all_cards) >= 6
        and parse_price(top_cards[0][1]) == Decimal("49.99")
        and parse_price(all_cards[-1][1]) == Decimal("7.99")
        and non_increasing
    )
    row = c.record(
        "TC-41", start,
        f"Tổng {len(all_cards)} thẻ; đầu={top_cards[0]}; cuối={all_cards[-1]}; đơn điệu giảm={non_increasing}",
        ok,
        capture=False,
    )

    # Assert
    assert row["passed"], f"TC-41 • {row['actual']}"


# ======================= TC-42 — Giá ở chi tiết so với thẻ =======================
def test_detail_matches_card_price_and_info(driver):
    """TC-42 • Đối chiếu tên, giá, mô tả Product Highlights và nút Add to cart trên trang chi tiết."""
    # Arrange
    c = Catalog(driver)
    c.reset_catalog_az()
    cards, _ = c.visible_cards()
    card_title, card_price = cards[0]

    # Act
    start = time.monotonic()
    c.open_product_at(0)
    detail_title = c.text_of("productTV")
    detail_price = c.text_of("priceTV")
    c.swipe("up", 0.85)
    time.sleep(0.35)
    highlights_label = c.text_of("productHeightLightsTV")
    desc = c.text_of("descTV")
    add_btn = c.text_of("cartBt")
    ok = (
        detail_title == card_title
        and detail_price == card_price
        and highlights_label == "Product Highlights"
        and len(desc) >= 20
        and add_btn == "Add to cart"
    )
    row = c.record(
        "TC-42", start,
        f"Thẻ=({card_title}, {card_price}); chi tiết=({detail_title}, {detail_price}, {highlights_label!r}, nút={add_btn!r})",
        ok,
    )

    # Assert
    assert row["passed"], f"TC-42 • {row['actual']}"


# ======================= TC-43 — Đổi màu =======================
def test_detail_change_color_variant(driver):
    """TC-43 • Chuyển đổi 4 biến thể màu trên Backpack và xác nhận vòng chọn `aroundIV` di chuyển đúng."""
    # Arrange
    c = Catalog(driver)
    c.reset_catalog_az()
    c.open_product_at(0)
    c.swipe("up", 0.85)
    time.sleep(0.35)
    sequence = ["Blue color", "Gray color", "Green color", "Black color"]

    # Act
    start = time.monotonic()
    initial_color = c.selected_color_desc()
    observed = [initial_color]
    for color_desc in sequence:
        c.wait.until(lambda d, cd=color_desc: d.find_element(By.ACCESSIBILITY_ID, cd)).click()
        time.sleep(0.3)
        selected = c.selected_color_desc()
        observed.append(selected)
        if color_desc == "Blue color":
            c.screenshot("TC-43")
    price_after = c.text_of("priceTV")
    ok = observed == ["Black color", *sequence] and price_after == "$ 29.99"
    row = c.record(
        "TC-43", start,
        f"Chuỗi màu được đánh dấu={observed}; giá giữ nguyên={price_after}",
        ok,
        capture=False,
    )

    # Assert
    assert row["passed"], f"TC-43 • {row['actual']}"


# ======================= TC-44 — Quay lại danh mục =======================
def test_detail_back_to_catalog(driver):
    """TC-44 • Quay lại từ trang chi tiết về danh mục Products, giữ giỏ hàng trống."""
    # Arrange
    c = Catalog(driver)
    c.reset_catalog_az()
    c.open_product_at(0)
    opened_title = c.text_of("productTV")

    # Act
    start = time.monotonic()
    driver.back()
    c.wait.until(lambda d: d.find_elements(By.ID, f"{PKG}:id/productRV"))
    time.sleep(0.3)
    heading = c.text_of("productTV")
    cards, _ = c.visible_cards()
    cart_empty = not driver.find_elements(By.ID, f"{PKG}:id/cartTV")
    ok = (
        opened_title == "Sauce Labs Backpack"
        and heading == "Products"
        and len(cards) >= 2
        and cart_empty
    )
    row = c.record(
        "TC-44", start,
        f"Mở={opened_title!r}; sau Back về {heading!r}, {len(cards)} thẻ hiển thị, giỏ trống={cart_empty}",
        ok,
    )

    # Assert
    assert row["passed"], f"TC-44 • {row['actual']}"
