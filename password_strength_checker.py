import getpass
import string

password = getpass.getpass("Enter Your Passwordto Check its Strength: ")

score = 0
missing = []

# 1. Length checking
if len(password) >= 8:
    score += 1
else:
    missing.append("password should at least 8 char long")

# 2. Lowercase check
if any(c.islower() for c in password):
    score += 1
else:
    missing.append("Add at least one lowercase letter")

# 3. Uppercase check
if any(c.isupper() for c in password):
    score += 1
else:
    missing.append("Add at least one uppercase letter")

# 4. Digit check
if any(c.isdigit() for c in password):
    score += 1
else:
    missing.append("Add at least one digit")

# 5. Special character check
if any(c in string.punctuation for c in password):
    score += 1
else:
    missing.append("Add at least one special character")

print("\npassword strength result")
print(f"score:{score}/5")

# Fixed logic: strength message
if score <= 2:
    print("password is weak")
elif score <= 4 and score > 2:
    print("password is medium")
elif score == 5:
    print("password is strong can be used")

# Fixed: print missing suggestions separately
if missing:
    print("\nSuggestions to improve your password:")
    for m in missing:
        print("-", m)
