from database import User, get_active_admins, get_session


def test_admin_lookup():
    session = get_session()
    session.add_all(
        [
            User(name="Alice", role="admin"),
            User(name="Bob", role="member"),
        ]
    )
    session.commit()

    admins = get_active_admins(session)
    assert admins == ["Alice"]
