import random
from faker import Faker

from models.contact import Contact
from pages.add_contact_page import ContactPage
from pages.contacts_page import ContactsPage

fake = Faker()
def test_add_contact_success_all_fields(authenticated_driver):
    contact_page = ContactPage(authenticated_driver)
    random_suffix = random.randint(1, 1000000)

    contact = Contact(
        name=fake.first_name(),
        last_name=fake.last_name(),
        phone=f"05012{random_suffix}",
        email=fake.email(),
        address=fake.street_address(),
        description=fake.sentence(nb_words=5)
    )

    print(random_suffix)

    contact_page.open_contact_form()
    contact_page.fill_contact_form(contact)
    contact_page.submit_contact()

    assert contact_page.contact_card_visible(contact.phone)


def test_add_contact_success_req_fields(authenticated_driver):
    contact_page = ContactPage(authenticated_driver)
    random_suffix = random.randint(1, 1000000)

    contact = Contact(
        "Anna",
        "Ansolis",
        f"05012{random_suffix}",
        f"test_anna_{random_suffix}@gmail.com",
        "TelAviv",
        ""
    )

    print(random_suffix)

    contact_page.open_contact_form()
    contact_page.fill_contact_form(contact)
    contact_page.submit_contact()

    assert contact_page.contact_card_visible(contact.phone)

def test_add_contact_invalid_phone_too_short(authenticated_driver):
    contact_page = ContactPage(authenticated_driver)

    contact = Contact(
        name=fake.first_name(),
        last_name=fake.last_name(),
        phone="050",
        email=fake.email(),
        address=fake.street_address(),
        description=fake.sentence(nb_words=5)
    )
    contact_page.create_contact(contact)
    assert contact_page.get_alert_text().strip() == " Phone not valid: Phone number must contain only digits! And length min 10, max 15!".strip()
    contact_page.accept_alert()

def test_add_contact_invalid_phone_too_long(authenticated_driver):
    contact_page = ContactPage(authenticated_driver)

    contact = Contact(
        name=fake.first_name(),
        last_name=fake.last_name(),
        phone="050123123456789012",
        email=fake.email(),
        address=fake.street_address(),
        description=fake.sentence(nb_words=5)
    )
    contact_page.create_contact(contact)
    assert contact_page.get_alert_text().strip() == "Phone not valid: Phone number must contain only digits! And length min 10, max 15!".strip()
    contact_page.accept_alert()

def test_add_contact_invalid_phone_letters(authenticated_driver):
    contact_page = ContactPage(authenticated_driver)

    contact = Contact(
        name=fake.first_name(),
        last_name=fake.last_name(),
        phone="hgdfgsfhifhisf",
        email=fake.email(),
        address=fake.street_address(),
        description=fake.sentence(nb_words=5)
    )
    contact_page.create_contact(contact)
    assert contact_page.get_alert_text().strip() == "Phone not valid: Phone number must contain only digits! And length min 10, max 15!".strip()
    contact_page.accept_alert()