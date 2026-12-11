import time

from playwright.sync_api import Page, expect


def test_UIValidation_ProductsAdd(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/#")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("button", name = "Sign In").click()
    iphone = page.locator("app-card").filter(has_text="iphone X")
    iphone.get_by_role("button").click() #Search will be limited here - It will search only inside one product
    samsung = page.locator("app-card").filter(has_text="Samsung Note 8")
    samsung.get_by_role("button").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)
    time.sleep(3)

