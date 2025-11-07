from typing import Optional, Iterable
import re
from playwright.sync_api import Page, expect


class BasePage:
    def __init__(self, page: Page, base_url: Optional[str] = None) -> None:
        self.page = page
        self.base_url = base_url.rstrip("/") if base_url else None

    def open(self, path: str = "/") -> None:
        if path.startswith("http"):
            url = path
        elif self.base_url:
            url = f"{self.base_url}{path if path.startswith('/') else '/' + path}"
        else:
            url = path
        self.page.goto(url)

    def ensure_header_menu_open(self) -> None:
        # Try to open burger/side menu if exists
        candidates = [
            self.page.get_by_role("button", name=re.compile("меню|menu", re.IGNORECASE)),
            self.page.locator("button[aria-label*='menu' i]"),
            self.page.locator("button[aria-label*='меню' i]"),
        ]
        for btn in candidates:
            try:
                if btn.first.is_visible():
                    btn.first.click()
                    break
            except Exception:
                continue

    def click_nav_by_text(self, text: str) -> None:
        self.ensure_header_menu_open()
        locator = self.page.get_by_role("link", name=text, exact=False)
        if not locator.first.is_visible():
            locator = self.page.locator(f"a:has-text('{text}')")
        locator.first.click()

    def wait_url_contains_any(self, fragments: Iterable[str]) -> None:
        escaped = [re.escape(frag) for frag in fragments]
        pattern = re.compile("(" + "|".join(escaped) + ")")
        expect(self.page).to_have_url(pattern)


