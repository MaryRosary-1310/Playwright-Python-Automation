from playwright.sync_api import Page, expect


def test_Placeholder(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible() #Check whether text box with mentioned placeholder is available or not
    page.get_by_role("button", name="Hide").click() #Clicks the Hide button
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden() #Hide the text box

    #Handling Alerts and Popups
    page.get_by_role("button", name="Confirm").click()
    page.on("dialog", lambda dialog: dialog.accept())

    #Handling Frames
    Frame = page.frame_locator("#courses-iframe") #Search the frame page  inside the parent HTML page
    Frame.get_by_role("link", name = "Job Support").click() #Clicks inside the frame page which is named as Job Support
    expect(Frame.locator("body")).to_contain_text("Job Support") #Assertion to find the particular text inside the Frame


