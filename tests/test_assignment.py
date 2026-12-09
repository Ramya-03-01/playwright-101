from playwright.sync_api import Page

from pages.simple_form_page import SimpleFormPage
from pages.slider_page import SliderPage
from pages.input_form_page import InputFormPage

PLAYGROUND_URL = "https://www.testmuai.com/selenium-playground/"


def _dismiss_banner(page: Page):
    # Inject a stylesheet rule to suppress the sticky "Kane Exploration" banner.
    # !important beats any inline style the banner timer script sets later,
    # and the style tag persists across SPA navigations on the same page.
    page.add_style_tag(content=".chfw-banner { display: none !important; }")


def test_simple_form_demo(page: Page):
    page.goto(PLAYGROUND_URL)
    _dismiss_banner(page)
    page.get_by_role("link", name="Simple Form Demo").click()
    # Wait for React to finish hydrating — without this, event handlers aren't
    # attached yet and the button JS never fires
    page.wait_for_load_state("networkidle")

    assert "simple-form-demo" in page.url

    msg = "Welcome to TestMu AI"
    form = SimpleFormPage(page)
    form.enter_message(msg)
    form.click_get_checked_value()

    assert form.get_your_message() == msg


def test_drag_drop_slider(page: Page):
    page.goto(PLAYGROUND_URL)
    _dismiss_banner(page)
    page.get_by_role("link", name="Drag & Drop Sliders").click()

    slider = SliderPage(page)
    slider.drag_to(95)

    assert slider.get_range_value() == "95"


def test_input_form_submit(page: Page):
    page.goto(PLAYGROUND_URL)
    _dismiss_banner(page)
    page.get_by_role("link", name="Input Form Submit").click()
    # Same React hydration wait — form submit JS handler must be attached
    page.wait_for_load_state("networkidle")

    form = InputFormPage(page)
    form.submit_empty()
    # HTML5 required validation fires: Chrome says "fill out", Firefox says "fill in"
    assert "fill" in form.get_validation_error().lower()

    form.fill_all(
        name="John Doe",
        email="john.doe@example.com",
        password="Test@1234",
        company="TestMu AI",
        website="https://www.testmuai.com",
        city="New York",
        address1="123 Main Street",
        address2="Apt 4B",
        state="New York",
        zipcode="10001",
    )
    form.select_country("United States")
    form.submit()

    assert "Thanks for contacting us, we will get back to you shortly." in form.get_success_message()
