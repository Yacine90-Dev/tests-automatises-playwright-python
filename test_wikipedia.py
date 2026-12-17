from playwright.sync_api import Page, expect

def test_recherche_sao_paulo(page: Page):
    page.goto("https://wikipedia.org")
    page.locator("input[name='search']").fill("Sao Paulo")
    page.keyboard.press("Enter")
    expect(page.get_by_role("heading", name="São Paulo").first).to_be_visible()

def test_recherche_yamoussoukro(page: Page):
    page.goto("https://wikipedia.org")
    page.locator("input[name='search']").fill("Yamoussoukro")
    page.keyboard.press("Enter")
    expect(page.get_by_role("heading", name="Yamoussoukro").first).to_be_visible()
