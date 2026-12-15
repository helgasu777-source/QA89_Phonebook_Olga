import pytest
from selenium import webdriver
import logging

from models.contact import Contact
from pages.add_contact_page import ContactPage
from pages.contacts_page import ContactsPage
from pages.faker_1 import fake
from pages.login_page import LoginPage
from tests.test_login import VALID_EMAIL, VALID_PASSWORD
from utils.logger_config import configure_logger

configure_logger()
logger = logging.getLogger(__name__)

@pytest.fixture(scope="function")
def driver():
    logger.info(f"Start driver")
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://telranedu.pages.dev/home")
    yield driver
    logger.info(f"End driver")
    driver.quit()

@pytest.fixture(scope="function")
def authenticated_driver(driver):

    login_page = LoginPage(driver)
    logger.info(f"Logging user")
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

    count = contacts_page.total_contact_card_count()
    if count<3:
        logger.warning(f"Contact list has {count} contact cards (<3), creating test data")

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