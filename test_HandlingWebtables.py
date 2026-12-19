from itertools import count

from playwright.sync_api import Page, expect

#Check the price of the Strawberry - Condition
# 1. Identify the price column
# 2. Identify the Strawberry row
# 3. Extract the price of Strawberry


#Handling WebTables
def test_HandlingWebTables(page: Page):

    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")

    for index in range(page.locator("th").count()): #Will return the count of the locators with tage name "th"
        if page.locator("th").nth(index).filter(has_text="Price").count()>0: #locating with tagname
            PriceColumn = index
            print(f"The column name is {PriceColumn}")
            break

    VegeRow = page.locator("tr").filter(has_text="Strawberry")
    expect(VegeRow.locator("td").nth(PriceColumn)).to_have_text("23")

#Handling Mouse Hover
def test_MouseHover(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.locator(".mouse-hover").hover() #Locating with class name
    page.get_by_role("link", name = "Top").click()
    page.locator("#mousehover").hover()  # Locating with Id
    page.get_by_role("link", name="Reload").click()