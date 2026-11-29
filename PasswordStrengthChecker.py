leaked_passwords = {"123456", "qwerty", "password", "admin123", "111111", "iloveyou"}
path = 'Report.txt'
user_passwords = [
    "qwerty",
    "MySecret2026!",
    "short",
    "Admin123",
    "superpasswordwithoutdigits",
    "CyberSec_99"
]

def check_password(pwd):
    if pwd.lower() in leaked_passwords:
        return 'DANGER: the password is leaked'
    if len(pwd) < 8:
        return 'WEAK: too short (less than 8 elements)'
    has_digit = False
    has_upper = False
    for char in pwd:
        if char.isdigit():
            has_digit = True
        if char.isupper():
            has_upper = True
    if not has_digit or not has_upper:
        return 'MEDIUM: needs an upper letter or digit'
    return 'STRONG'
with open(path, 'w', encoding='utf8') as file:
    for i in user_passwords:
        result = check_password(i)
        print(result)
        file.write(i + ' ' + '--->' + ' ' + result + '\n')
