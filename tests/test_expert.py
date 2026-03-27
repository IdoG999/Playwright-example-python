"""
Expert-level examples: API contracts, network stubs, abort, clock, and route continuations.
Uses public sandboxes (httpbin.org, JSONPlaceholder, demo.playwright.dev, dog.ceo) plus data URLs.
"""

from __future__ import annotations

import json
from typing import Any

import pytest
from playwright.sync_api import APIResponse, Page, expect

_HTTPBIN_TIMEOUT_MS = 60_000


def test_api_json_placeholder_single_post(api_request_context) -> None:
    response = api_request_context.get("https://jsonplaceholder.typicode.com/posts/2")
    assert response.ok
    post = response.json()
    assert post.get("id") == 2
    assert "title" in post
    assert post.get("userId") is not None


def test_api_json_placeholder_create_post(api_request_context) -> None:
    response = api_request_context.post(
        "https://jsonplaceholder.typicode.com/posts",
        data={"title": "expert", "body": "api-body", "userId": 1},
    )
    assert response.status == 201
    body = response.json()
    assert body.get("title") == "expert"
    assert body.get("body") == "api-body"
    assert body.get("userId") == 1
    assert "id" in body


def test_api_httpbin_echo_headers(api_request_context) -> None:
    response = api_request_context.get(
        "https://httpbin.org/headers",
        headers={"X-Playwright-Probe": "expert-suite"},
        timeout=_HTTPBIN_TIMEOUT_MS,
    )
    assert response.ok
    headers_block = response.json().get("headers") or {}
    assert headers_block.get("X-Playwright-Probe") == "expert-suite"


def test_api_httpbin_error_status(api_request_context) -> None:
    response = api_request_context.get(
        'https://httpbin.org/status/418',
        fail_on_status_code=False,
        timeout=_HTTPBIN_TIMEOUT_MS,
    )
    assert response.status == 418


def test_api_json_placeholder_graph_depth(api_request_context) -> None:
    response = api_request_context.get(
        "https://jsonplaceholder.typicode.com/users/1"
    )
    assert response.ok
    user = response.json()
    assert user.get("id") == 1
    address = user.get("address") or {}
    assert address.get("city")
    company = user.get("company") or {}
    assert company.get("name")


def test_stub_javascript_dependency_with_fulfill(page: Page) -> None:
    page.route(
        "**/cdn.fake/app-bundle.js",
        lambda route: route.fulfill(
            status=200,
            content_type="application/javascript; charset=utf-8",
            body="window.__APP_STUB__ = { version: '9.9.9-test' };",
        ),
    )
    try:
        page.goto(
            "data:text/html;charset=utf-8,"
            '<html><head></head><body><script src="https://cdn.fake/app-bundle.js"></script></body></html>'
        )
        stub = page.evaluate("() => window.__APP_STUB__")
        assert stub == {"version": "9.9.9-test"}
    finally:
        page.unroute_all()


def test_abort_blocking_third_party_script(page: Page) -> None:
    page.route("**/slow.test/**", lambda route: route.abort())
    try:
        page.set_content(
            """
            <html><body>
              <script src="https://slow.test/deadweight.js"></script>
              <p id="main">ready</p>
            </body></html>
            """
        )
        expect(page.locator("#main")).to_have_text("ready")
    finally:
        page.unroute_all()


def test_modify_outbound_request_headers(page: Page) -> None:
    def handle(route) -> None:
        headers = {**route.request.headers, "x-injected-by-test": "playwright-route"}
        route.continue_(headers=headers)

    page.route("https://httpbin.org/headers", handle)
    try:
        page.goto("https://httpbin.org/headers", timeout=_HTTPBIN_TIMEOUT_MS)
        body = page.locator("pre").inner_text()
        payload: dict[str, Any] = json.loads(body)
        echoed = payload.get("headers") or {}
        assert echoed.get("X-Injected-By-Test") == "playwright-route"
    finally:
        page.unroute_all()


def test_pass_through_with_json_rewrite(page: Page) -> None:
    def handle(route) -> None:
        response: APIResponse = route.fetch()
        fruits: list[dict[str, Any]] = response.json()
        fruits.insert(0, {"name": "Dragonfruit", "id": 99})
        route.fulfill(response=response, json=fruits)

    page.route("**/api/v1/fruits", handle)
    try:
        page.goto("https://demo.playwright.dev/api-mocking")
        expect(page.get_by_text("Dragonfruit", exact=True)).to_be_visible()
        expect(page.get_by_text("Strawberry", exact=True)).to_be_visible()
    finally:
        page.unroute_all()


def test_browser_clock_fixed_instant(page: Page) -> None:
    page.goto("about:blank")
    page.clock.install(time="2024-06-15T12:00:00.000Z")
    iso = page.evaluate("() => new Date().toISOString()")
    assert iso.startswith("2024-06-15T12:00:00")


@pytest.mark.parametrize(
    "dog_path,expected_key",
    [
        ("/api/breeds/list/all", "message"),
        ("/api/breeds/image/random", "message"),
    ],
)
def test_public_json_api_dog_ceo(
    api_request_context, dog_path: str, expected_key: str
) -> None:
    response = api_request_context.get(f"https://dog.ceo{dog_path}")
    assert response.ok
    body = response.json()
    assert expected_key in body
    assert body[expected_key]


def test_api_context_delete_no_body(api_request_context) -> None:
    response = api_request_context.delete(
        "https://jsonplaceholder.typicode.com/posts/1",
        fail_on_status_code=False,
    )
    assert response.status in (200, 204)
