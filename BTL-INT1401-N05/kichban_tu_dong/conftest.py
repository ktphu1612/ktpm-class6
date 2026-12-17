import os
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

PKG = "com.saucelabs.mydemoapp.android"


@pytest.fixture(scope="session")
def driver():
    """Khởi tạo một phiên Appium UiAutomator2 dùng chung cho cả bộ kiểm thử."""
    Path(os.getenv("EVIDENCE_DIR", "ketqua")).mkdir(parents=True, exist_ok=True)
    options = UiAutomator2Options().load_capabilities({
        "platformName": "Android", "appium:automationName": "UiAutomator2",
        "appium:udid": os.environ["ANDROID_SERIAL"], "appium:appPackage": PKG,
        "appium:appActivity": ".view.activities.SplashActivity", "appium:appWaitActivity": ".view.activities.MainActivity",
        "appium:appWaitDuration": 60000, "appium:uiautomator2ServerLaunchTimeout": 60000,
        "appium:noReset": True, "appium:forceAppLaunch": True,
        "appium:autoGrantPermissions": False})
    d = webdriver.Remote(os.getenv("APPIUM_URL", "http://127.0.0.1:4731"), options=options)
    try:
        yield d
    finally:
        d.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    result = yield
    report = result.get_result()
    driver = item.funcargs.get("driver")
    if report.failed and driver:
        path = Path(os.getenv("EVIDENCE_DIR", "ketqua"))
        try:
            driver.save_screenshot(str(path / (item.name + "-fail.png")))
        except Exception as error:
            report.sections.append(("Screenshot", str(error)))
