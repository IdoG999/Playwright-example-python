from playwright.sync_api import Locator, Page


class ButtonsPage:
    dynamic_click_message: Locator
    double_click_message: Locator
    right_click_message: Locator
    url = "/practice/buttons"

    def __init__(self, page: Page) -> None:
        self._page = page
        self.dynamic_click_message = page.get_by_text("You have done a dynamic click")
        self.double_click_message = page.get_by_text("You have done a double click")
        self.right_click_message = page.get_by_text("You have done a right click")

    def goto(self) -> None:
        self._page.goto(self.url)

    def click_dynamic(self) -> None:
        self._page.get_by_role("button", name="Click Me", exact=True).click()

    def double_click(self) -> None:
        self._page.get_by_role("button", name="Double Click Me").dblclick()

    def right_click(self) -> None:
        self._page.get_by_role("button", name="Right Click Me").click(button="right")
