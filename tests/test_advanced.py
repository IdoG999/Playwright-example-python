import json

from playwright.sync_api import Page, expect


def test_api_get_post(api_request_context) -> None:
    response = api_request_context.get("https://jsonplaceholder.typicode.com/posts/1")
    assert response.ok
    body = response.json()
    assert body.get("id") == 1
    assert "userId" in body
    assert "title" in body
    assert "body" in body


def test_api_post(api_request_context) -> None:
    response = api_request_context.post(
        "https://jsonplaceholder.typicode.com/posts",
        data={"title": "Test", "body": "Body", "userId": 1},
    )
    assert response.status == 201
    body = response.json()
    assert "id" in body
    assert body.get("title") == "Test"


def test_mock_api_custom_response(page: Page) -> None:
    def handle_route(route) -> None:
        route.fulfill(
            status=200,
            content_type="application/json",
            body=json.dumps([{"name": "Strawberry", "id": 21}]),
        )

    page.route("**/api/v1/fruits", handle_route)
    try:
        page.goto("https://demo.playwright.dev/api-mocking")
        expect(page.get_by_text("Strawberry", exact=True)).to_be_visible()
        expect(page.get_by_text("Banana")).to_be_hidden()
    finally:
        page.unroute_all()


def test_mock_api_modify_response(page: Page) -> None:
    def handle_route(route) -> None:
        response = route.fetch()
        data = response.json()
        data.append({"name": "Loquat", "id": 100})
        route.fulfill(response=response, json=data)

    page.route("**/api/v1/fruits", handle_route)
    try:
        page.goto("https://demo.playwright.dev/api-mocking")
        expect(page.get_by_text("Loquat", exact=True)).to_be_visible()
    finally:
        page.unroute_all()


def test_mock_navigator_geolocation(page: Page) -> None:
    page.goto("data:text/html,<html><body></body></html>")
    page.evaluate(
        """
        () => {
          const mockPosition = {
            coords: { latitude: 51.5074, longitude: -0.1278 },
            timestamp: Date.now(),
          };
          navigator.geolocation.getCurrentPosition = (success) => success(mockPosition);
        }
        """
    )
    result = page.evaluate(
        """() => {
          return new Promise((resolve) => {
            navigator.geolocation.getCurrentPosition(
              (p) => resolve({ lat: p.coords.latitude, lon: p.coords.longitude }),
              () => resolve({ lat: 0, lon: 0 })
            );
          });
        }"""
    )
    assert result["lat"] == 51.5074
    assert result["lon"] == -0.1278
