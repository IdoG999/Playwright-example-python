import re

from playwright.sync_api import Page, expect

from pages import BooksPage, PracticeFormPage


def test_practice_form_submit_full(page: Page, test_data) -> None:
    page.set_default_timeout(60_000)
    practice_form_page = PracticeFormPage(page)
    practice_form_page.goto()
    data = test_data.practice_form
    practice_form_page.fill_form(data)
    practice_form_page.submit()

    expect(practice_form_page.modal).to_be_visible()
    expect(practice_form_page.thanks_message).to_be_visible()
    expect(practice_form_page.modal).to_contain_text(data.first_name)
    expect(practice_form_page.modal).to_contain_text(data.last_name)


def test_books_search_and_filter(page: Page) -> None:
    books_page = BooksPage(page)
    books_page.goto()
    expect(books_page.get_book_by_title("Git Pocket Guide")).to_be_visible()
    expect(
        books_page.get_book_by_title("Learning JavaScript Design Patterns")
    ).to_be_visible()

    books_page.search("JavaScript")
    expect(
        books_page.get_book_by_title("Learning JavaScript Design Patterns")
    ).to_be_visible()
    expect(books_page.get_book_by_title("Speaking JavaScript")).to_be_visible()
    expect(books_page.get_book_by_title("Git Pocket Guide")).to_be_hidden()

    books_page.clear_search()
    expect(books_page.get_book_by_title("Git Pocket Guide")).to_be_visible()


def test_books_navigate_to_detail(page: Page) -> None:
    books_page = BooksPage(page)
    books_page.goto()
    books_page.click_book("GitPocketGuide")

    expect(page).to_have_url(re.compile(r"/books"))


def test_multi_step_form_then_books(page: Page, test_data) -> None:
    page.set_default_timeout(60_000)
    form_data = test_data.create_practice_form_data(
        {
            "first_name": "Jane",
            "last_name": "Smith",
            "email": "jane@example.com",
            "gender": "female",
            "mobile": "1234567890",
        }
    )

    practice_form_page = PracticeFormPage(page)
    practice_form_page.goto()
    practice_form_page.fill_form(form_data)
    practice_form_page.submit()

    expect(practice_form_page.thanks_message).to_be_visible()
    practice_form_page.close_modal()

    books_page = BooksPage(page)
    books_page.goto()
    books_page.search("Eloquent")
    expect(books_page.get_book_by_title("Eloquent JavaScript")).to_be_visible()
