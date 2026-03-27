from playwright.sync_api import Locator, Page


class BooksPage:
    search_box: Locator
    url = "/practice/books"

    def __init__(self, page: Page) -> None:
        self._page = page
        self.search_box = page.locator("#searchBox")

    def goto(self) -> None:
        self._page.goto(self.url)

    def search(self, query: str) -> None:
        self.search_box.fill(query)

    def clear_search(self) -> None:
        self.search_box.fill("")

    def click_book(self, book_id: str) -> None:
        self._page.locator(f"#see-book-{book_id}").click()

    def get_book_by_title(self, title: str) -> Locator:
        return self._page.get_by_text(title)
