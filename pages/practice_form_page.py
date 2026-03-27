from typing import TYPE_CHECKING

from playwright.sync_api import Locator, Page

if TYPE_CHECKING:
    from tests.fixtures.test_data import PracticeFormData


class PracticeFormPage:
    modal: Locator
    thanks_message: Locator
    url = "https://demoqa.com/automation-practice-form"

    def __init__(self, page: Page) -> None:
        self._page = page
        self.modal = page.locator(".modal-content")
        self.thanks_message = page.get_by_text("Thanks for submitting the form")

    def goto(self) -> None:
        self._page.goto(self.url)

    def fill_form(self, data: "PracticeFormData") -> None:
        gender_map = {"male": 1, "female": 2, "other": 3}
        self._page.locator("#firstName").fill(data.first_name)
        self._page.locator("#lastName").fill(data.last_name)
        self._page.locator("#userEmail").fill(data.email)
        self._page.locator(f"#gender-radio-{gender_map[data.gender]}").check()
        self._page.locator("#userNumber").fill(data.mobile)
        self._page.locator("#dateOfBirthInput").fill(data.date_of_birth)
        self._page.locator("#hobbies-checkbox-1").check()
        self._page.locator("#currentAddress").fill(data.address)

        self._page.locator("#state").click()
        self._page.get_by_text(data.state, exact=True).click()
        self._page.locator("#city").click()
        self._page.get_by_text(data.city, exact=True).click()

    def submit(self) -> None:
        self._page.get_by_role("button", name="Submit").click()

    def close_modal(self) -> None:
        self._page.locator("#closeLargeModal").click()
