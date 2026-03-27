from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page, base_path: str = "") -> None:
        self._page = page
        self._base_path = base_path

    def goto_path(self, path: str) -> None:
        url = path if path.startswith("http") else self._base_path + path
        self._page.goto(url)
