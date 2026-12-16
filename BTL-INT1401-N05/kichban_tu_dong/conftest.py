import os
from pathlib import Path

import pytest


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
