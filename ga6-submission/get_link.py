from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto('https://exam.sanand.workers.dev/tds-2026-09-ga6')
    # Click the link for 'Open your chart'
    link = page.locator('a:has-text("Open your chart")').get_attribute('href')
    print("Found chart link:", link)
    browser.close()
