from src.ui_navigation import (
    PAGE_DEFINITIONS,
    nav_item_class,
    page_title,
    render_nav_item_html,
    render_nav_rail_html,
    render_page_header_html,
    validate_page_key,
)


def test_page_definitions_include_required_pages() -> None:
    assert {
        "home",
        "input",
        "forecast",
        "scenarios",
        "report",
        "history",
        "excel",
        "audit",
    }.issubset(PAGE_DEFINITIONS)


def test_validate_page_key_uses_home_fallback() -> None:
    assert validate_page_key("home") == "home"
    assert validate_page_key("unknown") == "home"
    assert validate_page_key(None) == "home"


def test_page_title_maps_business_labels() -> None:
    assert page_title("scenarios") == "시나리오"
    assert page_title("excel") == "Excel 공유"


def test_nav_item_marks_active_page() -> None:
    assert nav_item_class("scenarios", "scenarios") == "nav-item active"
    assert nav_item_class("report", "scenarios") == "nav-item"

    html = render_nav_item_html("scenarios", "scenarios")

    assert 'class="nav-item active"' in html
    assert "?page=scenarios" in html


def test_nav_rail_and_page_header_render_without_streamlit() -> None:
    nav_html = render_nav_rail_html("home")
    header_html = render_page_header_html("forecast", subtitle="detail")

    assert "nav-rail" in nav_html
    assert "nav-item active" in nav_html
    assert "page-header" in header_html
    assert "KPI · 예측" in header_html
