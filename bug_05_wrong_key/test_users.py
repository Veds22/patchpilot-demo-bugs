from users import contact_line


def test_contact_line():
    user = {"name": "Asha", "email": "asha@example.com"}
    assert contact_line(user) == "Asha <asha@example.com>"
