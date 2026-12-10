import uuid

from models.user import User
from pages.registration_page import RegistrationPage


def test_registration_success(driver):
    registration_page = RegistrationPage(driver)
    random_suffix = uuid.uuid4().hex[:8]

    user = User(
        f"marfa_test_{random_suffix}@gm.com",
        "Password1234$"
    )
    registration_page.open_registration_form()
    registration_page.fill_email(user.username)
    registration_page.fill_password(user.password)
    registration_page.submit_registration()
    assert registration_page.is_register() is True

def test_registration_with_invalid_email(driver):
    registration_page = RegistrationPage(driver)


    user = User(
        "maria_testgm.com",
        "Password1234$"
    )
    registration_page.open_registration_form()
    registration_page.fill_email(user.username)
    registration_page.fill_password(user.password)
    registration_page.submit_registration()
    assert "Wrong email or password format" in registration_page.get_alert_text()
    registration_page.accept_alert()

def test_registration_with_invalid_password(driver):
    registration_page = RegistrationPage(driver)

    user = User(
        "manuel65@gmail.com",
        "Manuel1234!"
    )
    registration_page.open_registration_form()
    registration_page.fill_email(user.username)
    registration_page.fill_password(user.password)
    registration_page.submit_registration()
    assert "Wrong email or password format" in registration_page.get_alert_text()
    registration_page.accept_alert()

def test_registration_with_already_existed_user(driver):
    registration_page = RegistrationPage(driver)

    user = User(
        "student1@gmail.com",
        "Q1w2e3r4t5*"
    )
    registration_page.open_registration_form()
    registration_page.fill_email(user.username)
    registration_page.fill_password(user.password)
    registration_page.submit_registration()
    assert registration_page.get_alert_text() == "User already exist"
    registration_page.accept_alert()

