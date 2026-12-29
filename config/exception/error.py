

# app/services/errors.py
class EmailAlreadyRegistered(Exception):
    pass

class WrongCurrentPassword(Exception):
    pass

class IncorrectConfirmPassword(Exception):
    pass