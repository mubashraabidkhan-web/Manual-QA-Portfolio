from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://the-internet.herokuapp.com/login")
    page.fill("#username", "tomsmith")
    page.fill("#password", "SuperSecretPassword!")
    page.click("button[type=submit]")
    page.wait_for_url("**/secure")
    assert page.is_visible("text=You logged into a secure area!")
    page.wait_for_timeout(3000)
    browser.close()
