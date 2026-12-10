import pytest
from selenium import webdriver

from models.contact import Contact
from pages.add_contact_page import ContactPage
from pages.contacts_page import ContactsPage
from pages.faker_1 import fake
from pages.login_page import LoginPage
from tests.test_login import VALID_EMAIL, VALID_PASSWORD


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://telranedu.pages.dev/home")
    yield driver

    driver.quit()

@pytest.fixture
def authenticated_driver(driver):
    login_page = LoginPage(driver)
    login_page.open_login_form()
    login_page.fill_email(VALID_EMAIL)
    login_page.fill_password(VALID_PASSWORD)
    login_page.submit_login()

    return driver

@pytest.fixture
def ensure_min_contacts(authenticated_driver):
    contacts_page = ContactsPage(authenticated_driver)
    contact_page = ContactPage(authenticated_driver)
    contacts_page.open_contacts_page()

    while contacts_page.total_contact_card_count()<3:
        contact_example = Contact(
            name=fake.name(),
            last_name=fake.last_name(),
            phone=fake.unique.numerify("05########"),
            email=fake.unique.email(),
            address=fake.address(),
            description=fake.sentence(nb_words=5)
        )
        contact_page.create_contact(contact_example)
    return authenticated_driver