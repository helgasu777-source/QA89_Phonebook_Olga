from datetime import datetime
import re
from pathlib import Path

import pytest
from selenium import webdriver
import logging

from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver

from models.contact import Contact
from pages.add_contact_page import ContactPage
from pages.contacts_page import ContactsPage
from pages.faker_1 import fake
from pages.login_page import LoginPage
from tests.test_login import VALID_EMAIL, VALID_PASSWORD
from utils.logger_config import configure_logger
from utils.selenium_listener import SeleniumEventListener

configure_logger()
logger = logging.getLogger(__name__)
SCREENSHOTS_DIR = Path(__file__).parent / "screenshots"

@pytest.fixture(scope="function")
def driver():
    logger.info(f"Start driver")
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://telranedu.pages.dev/home")

    yield EventFiringWebDriver(driver, SeleniumEventListener())

    logger.info(f"End driver")
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item,"rep_"+ report.when, report)

@pytest.fixture(autouse=True)
def save_screenshot_on_failure(request,driver):
    yield

    setup_report =  getattr(request.node,"rep_setUp",None)
    call_report =  getattr(request.node,"rep_call",None)
    failed = (setup_report and setup_report.failed) or (call_report and call_report.failed)

    if not failed:
        return

    SCREENSHOTS_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    safe_test_name = re.sub(r'[<>:"/\|?*"]', '_', request.node.name)
    filename = f"{safe_test_name}_{timestamp}.png"
    screenshot_path = SCREENSHOTS_DIR / filename

    logger.error("Test failed: %s", request.node.nodeid)
    if driver.save_screenshot(str(screenshot_path)):
        logger.info(f"Screenshot saved: %s", screenshot_path)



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