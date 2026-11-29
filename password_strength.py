def check_password(password):
    if len(password) < 8:
        return "Weak: Use at least 8 characters."
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    if has_upper and has_digit:
        return "Strong password!"
    return "Medium: Add uppercase letters and numbers."

pwd = input("Enter a password to test: ")
print(check_password(pwd))
