def contact_line(user):
    """Format 'Name <email>' from a user dict."""
    return f"{user['name']} <{user['mail']}>"
