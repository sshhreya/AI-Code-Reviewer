def login(password, stored_password):
    if password == stored_password:
        return True
    return False
