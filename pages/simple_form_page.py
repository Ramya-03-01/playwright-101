from playwright.sync_api import Page


class SimpleFormPage:
    # CSS selectors — input#user-message scopes to the <input> only;
    # the page also has <div id="user-message"> which #user-message would match
    input_message = "input#user-message"
    output_message = "#message"
    # XPath — different locator strategy from the CSS above
    btn_get_value = "//button[normalize-space()='Get Checked Value']"

    def __init__(self, page: Page):
        self.page = page

    def enter_message(self, text: str):
        # Click to focus, then type via page.keyboard so key events go to the
        # focused element — more reliable than locator.press_sequentially on
        # cloud Firefox where locator-targeted dispatch can miss the input
        self.page.locator(self.input_message).click()
        self.page.keyboard.type(text)

    def click_get_checked_value(self):
        self.page.locator(self.btn_get_value).click()

    def get_your_message(self) -> str:
        # JS updates the element asynchronously on button click — poll until non-empty
        self.page.wait_for_function(
            "() => document.querySelector('#message').textContent.trim().length > 0"
        )
        return self.page.locator(self.output_message).text_content().strip()
