from typing import TYPE_CHECKING

from playwright.sync_api import Locator, Page

if TYPE_CHECKING:
    from tests.fixtures.test_data import TextBoxFormData


class TextBoxPage:
    output: Locator
    url = "/practice/text-box"

    def __init__(self, page: Page) -> None:
        self._page = page
        self.output = page.locator("#output")

    def goto(self) -> None:
        self._page.goto(self.url)

    def fill_form(self, data: "TextBoxFormData") -> None:
        self._page.locator("#userName").fill(data.full_name)
        self._page.locator("#userEmail").fill(data.email)
        self._page.locator("#currentAddress").fill(data.current_address)
        self._page.locator("#permanentAddress").fill(data.permanent_address)

    def submit(self) -> None:
        self._page.get_by_role("button", name="Submit").click()
