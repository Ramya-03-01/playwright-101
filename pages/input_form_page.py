from playwright.sync_api import Page


class InputFormPage:
    # Unique field IDs — avoids strict mode violations from other forms
    # embedded in the page footer/header that share the same name attributes
    name_field = "#name"
    email_field = "#inputEmail4"
    password_field = "#inputPassword4"
    company_field = "#company"
    website_field = "#websitename"
    # Scoped to #seleniumform because other selects exist on the page
    country_select = "#seleniumform select[name='country']"
    city_field = "#inputCity"
    address1_field = "#inputAddress1"
    address2_field = "#inputAddress2"
    # State input has no name attribute — only id
    state_field = "#inputState"
    zip_field = "#inputZip"
    # Success element is hidden via CSS class; JS flips display:block after submit
    success_msg = "p.success-msg"

    def __init__(self, page: Page):
        self.page = page

    def submit_empty(self):
        # ARIA role locator — third distinct locator strategy in this project
        self.page.get_by_role("button", name="Submit").click()

    def get_validation_error(self) -> str:
        # Form uses HTML5 required validation — no custom DOM error element;
        # the browser sets validationMessage on the first invalid field
        return self.page.locator(self.name_field).evaluate("el => el.validationMessage")

    def fill_all(self, name, email, password, company, website, city, address1, address2, state, zipcode):
        self.page.locator(self.name_field).fill(name)
        self.page.locator(self.email_field).fill(email)
        self.page.locator(self.password_field).fill(password)
        self.page.locator(self.company_field).fill(company)
        self.page.locator(self.website_field).fill(website)
        self.page.locator(self.city_field).fill(city)
        self.page.locator(self.address1_field).fill(address1)
        self.page.locator(self.address2_field).fill(address2)
        self.page.locator(self.state_field).fill(state)
        self.page.locator(self.zip_field).fill(zipcode)

    def select_country(self, country_text: str):
        self.page.locator(self.country_select).select_option(label=country_text)

    def submit(self):
        self.page.get_by_role("button", name="Submit").click()

    def get_success_message(self) -> str:
        self.page.locator(self.success_msg).wait_for()
        return self.page.locator(self.success_msg).text_content().strip()
