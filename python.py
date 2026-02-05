import random
import string

def password_strength(length):
    if length < 6:
        return "Weak ❌"
    elif length < 10:
        return "Medium ⚠️"
    else:
        return "Strong ✅"

def generate_password(length):
    # Mandatory characters
    upper = random.choice(string.ascii_uppercase)
    lower = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    special = random.choice(string.punctuation)

    # Remaining characters
    remaining = length - 4
    all_chars = string.ascii_letters + string.digits + string.punctuation
    others = ''.join(random.choice(all_chars) for _ in range(remaining))

    # Combine and shuffle
    password_list = list(upper + lower + digit + special + others)
    random.shuffle(password_list)

    return ''.join(password_list)

# -------- Main Program --------
print("🔐 SIMPLE PASSWORD GENERATOR")
print("-" * 30)

try:
    length = int(input("Enter desired password length: "))

    if length < 4:
        print("❌ Password length must be at least 4")
    else:
        password = generate_password(length)
        strength = password_strength(length)

        print("\n✅ Password Generated Successfully!")
        print("Generated Password :", password)
        print("Password Strength  :", strength)

except ValueError:
    print("❌ Please enter a valid number")
