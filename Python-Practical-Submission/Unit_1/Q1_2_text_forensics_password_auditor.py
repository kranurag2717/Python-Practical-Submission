# Name: YOUR NAME | Roll No: YOUR ROLL NUMBER | Unit: 1 | Question: 1.2
import re
import string

def mask_contact(text):
    # Mask email addresses and phone-like digit sequences in a preview.
    text = re.sub(r'([\w.])[\w.+-]*(@[\w.-]+)', r'\1***\2', text)
    return re.sub(r'\b\d{6,}\b', lambda m: "*" * (len(m.group()) - 4) + m.group()[-4:], text)

def password_score(password):
    checks = {
        "At least 10 characters": len(password) >= 10,
        "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a special symbol": any(c in string.punctuation for c in password),
        "Contains no spaces": not any(c.isspace() for c in password),
    }
    return checks, sum(checks.values())

def main():
    paragraph = input("Enter a multi-word paragraph: ").strip()
    password = input("Enter a candidate password: ")

    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
    print("\n--- TEXT FORENSICS REPORT ---")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    print("Uppercase:", sum(c.isupper() for c in paragraph))
    print("Lowercase:", sum(c.islower() for c in paragraph))
    print("Digits:", sum(c.isdigit() for c in paragraph))
    print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in paragraph))
    print("Spaces:", sum(c.isspace() for c in paragraph))
    palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    print("Palindrome words:", palindrome_words or "None")
    print("Reversed words:", [w[::-1] for w in words])
    print("Masked preview:", mask_contact(paragraph))

    checks, score = password_score(password)
    print("\n--- PASSWORD POLICY ---")
    for rule, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}: {rule}")
    print(f"Strength score: {score}/5")

if __name__ == "__main__":
    main()
