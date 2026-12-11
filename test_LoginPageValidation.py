import time

from playwright.sync_api import Page, expect, Playwright


#new_context() method to initialize a new browser context
def test_playwright1(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.trivago.com/")


#Page method to avoid multiple lines of code
def test_playwright2(page:Page):
    page.goto("https://www.trivago.com/")

#Login Positive Testcase
def test_locators(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("consult")
    page.locator("#terms").check()
    page.get_by_role("button", name = "Sign In").click()
    time.sleep(5)

#Login Negative Testcase
def test_login_negative(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2222") #Incorrect password
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()

#Test Running in Firefox browser
def test_firefox_browser_run(playwright: Playwright):
    firefox_browser = playwright.firefox.launch(headless=False)
    page = firefox_browser.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("consult")
    page.locator("#terms").check()
    page.get_by_role("button", name = "Sign In").click()
    time.sleep(5)