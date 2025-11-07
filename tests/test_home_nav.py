import allure
import pytest
from playwright.sync_api import Page
from pages.home_page import HomePage


@pytest.mark.nav
@pytest.mark.parametrize("link_text,expected_fragments", list(HomePage.NAV_EXPECTATIONS.items()))
def test_homepage_navigation_links(page: Page, base_url: str, link_text: str, expected_fragments: list[str]) -> None:
    home = HomePage(page, base_url)
    with allure.step("Open homepage"):
        home.open_home()

    with allure.step(f"Click nav link: {link_text}"):
        home.click_nav_by_text(link_text)

    with allure.step(f"Verify URL contains one of: {expected_fragments}"):
        home.wait_url_contains_any(expected_fragments)


