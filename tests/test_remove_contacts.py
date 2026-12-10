from pages.contacts_page import ContactsPage


def test_remove_contacts(ensure_min_contacts):
    contacts_page = ContactsPage(ensure_min_contacts)

    contacts_page.open_contacts_page()
    count_before = contacts_page.total_contact_card_count()
    contacts_page.open_first_contact()
    contacts_page.remove_current_contact()
    count_after = contacts_page.total_contact_card_count()

    assert count_after == count_before-1

def test_remove_all_contacts(ensure_min_contacts):
    contacts_page = ContactsPage(ensure_min_contacts)
    contacts_page.open_contacts_page()
    contacts_page.remove_all_contacts()
    assert contacts_page.total_contact_card_count() == 0