from playwright.sync_api import Page


class SliderPage:
    # div#slider3 is the container for the "Default value 15" slider;
    # its output has id="rangeSuccess"
    slider_15 = "#slider3 input[type=range]"
    value_15 = "#rangeSuccess"

    def __init__(self, page: Page):
        self.page = page

    def drag_to(self, target: int):
        slider = self.page.locator(self.slider_15)
        slider.scroll_into_view_if_needed()

        box = slider.bounding_box()
        # Click near the left edge — a real mouse click gives proper keyboard focus
        # on macOS Firefox (plain focus() only sets script focus, not user focus,
        # so arrow keys are ignored in that environment without this click)
        self.page.mouse.click(box["x"] + 2, box["y"] + box["height"] / 2)

        # Read the value the click actually landed on (not the HTML attribute)
        current = int(slider.evaluate("el => el.value"))
        steps = target - current
        key = "ArrowRight" if steps > 0 else "ArrowLeft"
        for _ in range(abs(steps)):
            slider.press(key)

    def get_range_value(self) -> str:
        return self.page.locator(self.value_15).text_content().strip()
