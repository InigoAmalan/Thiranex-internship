import re
import random
import string
import hashlib

# Get password from user
password = input("Enter a password to analyze: ")

score = 0
feedback = []

# Length Check
if len(password) >= 12:
    score += 2
elif len(password) >= 8:
    score += 1
else:
    feedback.append("Password should be at least 8 characters long.")

# Uppercase Check
if re.search(r"[A-Z]", password):
    score += 1
else:
    feedback.append("Add uppercase letters.")

# Lowercase Check
if re.search(r"[a-z]", password):
    score += 1
else:
    feedback.append("Add lowercase letters.")

# Number Check
if re.search(r"\d", password):
    score += 1
else:
    feedback.append("Add numbers.")

# Special Character Check
if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
    score += 1
else:
    feedback.append("Add special characters.")

# Strength Rating
if score <= 2:
    strength = "Weak"
elif score <= 4:
    strength = "Moderate"
elif score <= 5:
    strength = "Strong"
else:
    strength = "Very Strong"

print("\nPassword Strength:", strength)

if feedback:
    print("\nSuggestions:")
    for item in feedback:
        print("-", item)

# Optional Password Reuse Check
choice = input("\nCheck against old passwords? (yes/no): ").lower()

if choice == "yes":
    n = int(input("How many old passwords do you want to enter? "))

    old_hashes = []

    for i in range(n):
        old_pwd = input(f"Enter old password {i+1}: ")
        old_hashes.append(
            hashlib.sha256(old_pwd.encode()).hexdigest()
        )

    current_hash = hashlib.sha256(password.encode()).hexdigest()

    if current_hash in old_hashes:
        print("⚠ Password has been used before.")
    else:
        print("✓ Password has not been used before.")

# Generate Strong Password Suggestions
num = int(input("\nHow many strong password suggestions do you need? "))

print("\nSuggested Passwords:")
for _ in range(num):
    strong_pwd = ''.join(
        random.choice(
            string.ascii_letters +
            string.digits +
            "!@#$%^&*"
        ) for _ in range(14)
    )
    print(strong_pwd)