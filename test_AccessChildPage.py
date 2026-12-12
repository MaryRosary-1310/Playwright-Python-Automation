from shlex import split

from playwright.sync_api import Page

#Assessing the Child tab from the Parent tab
def test_AccessChildPage(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/#")
    with page.expect_popup() as new_page: # Handling new tabs and popup windows
        page.locator(".blinkingText").first.click() # .first - It will select the first matching element
        Child_Page = new_page.value
        Statement = Child_Page.locator(".red").text_content() #text - Please email us at mentor@rahulshettyacademy.com with below template to receive response
        print(Statement)

# Adding Python string method to retrieve the values with Assertion check
def test_AccessOnlyEmailString(page: Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/#")
    with page.expect_popup() as new_tab:
        page.locator(".blinkingText").first.click()
        Child_Tab = new_tab.value
        Context = Child_Tab.locator(".red").text_content() #text - Please email us at mentor@rahulshettyacademy.com with below template to receive response
        print(Context)
        Email = Context.split("at") #[0] - Please email us, [1] -  mentor@rahulshettyacademy.com with below template to receive response
        Text = Email[1].strip().split(" ")[0]
        assert Text == "mentor@rahulshettyacademy.com"
        print(Text)
