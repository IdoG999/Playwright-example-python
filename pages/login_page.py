import re
from typing import TYPE_CHECKING

from playwright.sync_api import Locator, Page

if TYPE_CHECKING:
    from tests.fixtures.test_data import LoginCredentials


class LoginPage:
    error_message: Locator
    back_to_login_link: Locator
    url = "/practice/login"
    demo_qa_login_url = "https://demoqa.com/login"

    def __init__(self, page: Page) -> None:
        self._page = page
        self.error_message = page.locator("#name")
        self.back_to_login_link = page.get_by_text(re.compile(r"back to login", re.IGNORECASE))

    def goto(self) -> None:
        self._page.goto(self.url)

    def goto_demo_qa(self) -> None:
        self._page.goto(self.demo_qa_login_url)

    def fill_credentials(self, creds: "LoginCredentials") -> None:
        self._page.locator("#userName").fill(creds.user_name)
        self._page.locator("#password").fill(creds.password)

    def login(self) -> None:
        self._page.locator("#login").click()

    def click_new_user(self) -> None:
        self._page.locator("#newUser").click()
