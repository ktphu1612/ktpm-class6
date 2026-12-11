"""
Cấu hình tùy biến báo cáo HTML riêng cho Tuần 7 (pytest-html).

Chỉ kích hoạt khi xuất báo cáo vào thư mục tuan-07/ (ví dụ:
    pytest tuan-07/test_product_detail.py --html=tuan-07/report.html --self-contained-html -v
hoặc chạy trực tiếp:
    python tuan-07/test_product_detail.py
) để không ảnh hưởng tới báo cáo của các tuần khác khi chạy pytest ở thư mục gốc.
"""

from html import escape
from pathlib import Path

import pytest

THU_MUC_TUAN_07 = Path(__file__).resolve().parent
_bat_tuy_bien_html = False


def _la_bao_cao_tuan_07(config) -> bool:
    """Kiểm tra xem đường dẫn --html hiện tại có nằm trong thư mục tuan-07/ không."""
    htmlpath = getattr(config.option, "htmlpath", None)
    if not htmlpath:
        return False
    return Path(htmlpath).resolve().parent == THU_MUC_TUAN_07


def pytest_html_report_title(report):
    """Đặt tiêu đề tiếng Việt riêng cho báo cáo HTML của Tuần 7."""
    global _bat_tuy_bien_html
    _bat_tuy_bien_html = _la_bao_cao_tuan_07(report.config)
    if _bat_tuy_bien_html:
        report.title = "Báo cáo kiểm thử Tuần 7 – Chi tiết sản phẩm & quay lại (Nhóm A1)"


def pytest_html_results_summary(prefix, summary, postfix, session):
    """Bổ sung thông tin nhóm, ứng dụng và mục tài liệu áp dụng vào phần tóm tắt báo cáo."""
    if not _la_bao_cao_tuan_07(session.config):
        return
    prefix.extend(
        [
            "<p><strong>Nhóm thực hiện:</strong> Nhóm App 1 (Team A1)</p>",
            "<p><strong>Ứng dụng kiểm thử:</strong> Swag Labs Android (<code>com.swaglabsmobileapp</code>)</p>",
            "<p><strong>Chức năng Tuần 7:</strong> Chi tiết sản phẩm &amp; quay lại (<code>tuan-07/test_product_detail.py</code>)</p>",
            "<p><strong>Mục tài liệu selenium-python:</strong> 3.6 History and location, 5.1 Explicit Waits, 7.19 Remote WebDriver, 7.1 Exceptions</p>",
        ]
    )


def pytest_html_results_table_header(cells):
    """Thêm cột mô tả test case vào bảng kết quả của báo cáo Tuần 7."""
    if _bat_tuy_bien_html:
        cells.insert(2, "<th>Mô tả test case</th>")


def pytest_html_results_table_row(report, cells):
    """Điền docstring tiếng Việt của từng hàm test vào cột Mô tả test case."""
    if _bat_tuy_bien_html:
        mo_ta = getattr(report, "mo_ta_test", "")
        cells.insert(2, f"<td>{escape(mo_ta)}</td>")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Gắn mô tả docstring của hàm kiểm thử vào đối tượng report để hiển thị trên HTML."""
    outcome = yield
    report = outcome.get_result()
    doc = (item.function.__doc__ or "").strip() if hasattr(item, "function") else ""
    report.mo_ta_test = doc.splitlines()[0].strip() if doc else ""
