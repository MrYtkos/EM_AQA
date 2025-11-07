from typing import Dict
from pages.base_page import BasePage


class HomePage(BasePage):
    NAV_SELECTORS: Dict[str, str] = {
        "О нас": "a.tn-atom[href*='#about']",
        "Контакты": "a.tn-atom[href*='#contact']",
        "Отзывы": "a.tn-atom[href*='#Reviews']",
        "Услуги": "a.tn-atom[href*='#moreinfo']",
        "Проекты": "a.tn-atom[href*='#cases']",
        "Выбрать специалиста": "a.tn-atom[href*='#specialists']",
    }

    NAV_EXPECTATIONS: Dict[str, list[str]] = {
        "О нас": ["#about", "about"],
        "Контакты": ["#contact", "#contacts", "contact", "contacts"],
        "Отзывы": ["#Reviews", "Reviews"],
        "Услуги": ["#moreinfo", "moreinfo"],
        "Проекты": ["#cases", "cases"],
        "Выбрать специалиста": ["#specialists", "specialists"],
    }

    def open_home(self) -> None:
        if self.base_url:
            self.open("/")
        else:
            self.open("https://effective-mobile.ru")

    def click_nav_by_text(self, text: str) -> None:  # override to use selectors if known
        selector = self.NAV_SELECTORS.get(text)
        if selector:
            self.ensure_header_menu_open()
            self.page.locator(selector).first.click()
            return
        super().click_nav_by_text(text)


