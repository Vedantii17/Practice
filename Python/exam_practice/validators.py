# import re

# def validate_email(email):
#     pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
#     return bool(re.match(pattern, email))

# def validate_phone(phone):
#     pattern = r"^[6-9]\d{9}$"   # 10-digit Indian mobile number
#     return bool(re.match(pattern, phone))

# def validate_password(password):
#     # At least 8 chars, 1 uppercase, 1 digit, 1 special char
#     pattern = r"^(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&]).{8,}$"
#     return bool(re.match(pattern, password))

import re

def validate_email(email):
    pattern= r"^[\w\._]+@[\w\._]+\.\w+$"
    return bool(re.match(pattern,email))
def validate_id(id):
    pattern= r"^PAT\d{3}$"
    return bool(re.match(pattern,id))
def validate_mobile(mobile):
    pattern=r"^[6-9]\d{9}$"
    return bool(re.match(pattern,mobile))