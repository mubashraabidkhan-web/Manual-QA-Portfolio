from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://the-internet.herokuapp.com/login")
    page.fill("#username", "tomsmith")
    page.fill("#password", "galat123")
    page.click("button[type=submit]")
    assert page.is_visible("text=Your password is invalid!")
    page.wait_for_timeout(3000)
    browser.close()
