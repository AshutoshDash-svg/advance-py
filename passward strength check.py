import re
from dataclasses import dataclass
from enum import Enum
from getpass import getpass


class StrengthLevel(Enum):
    VERY_WEAK = "Very Weak ❌"
    WEAK = "Weak ⚠"
    MEDIUM = "Medium 🟡"
    STRONG = "Strong 🟢"
    VERY_STRONG = "Very Strong 🔐"


@dataclass
class PasswordReport:
    score: int
    strength: StrengthLevel
    feedback: list


class PasswordChecker:
    def __init__(self, password: str):
        self.password = password
        self.score = 0
        self.feedback = []

    def check_length(self):
        if len(self.password) >= 8:
            self.score += 2
        else:
            self.feedback.append("Password should be at least 8 characters long.")

    def check_uppercase(self):
        if re.search(r"[A-Z]", self.password):
            self.score += 1
        else:
            self.feedback.append("Add at least one uppercase letter.")

    def check_lowercase(self):
        if re.search(r"[a-z]", self.password):
            self.score += 1
        else:
            self.feedback.append("Add at least one lowercase letter.")

    def check_digits(self):
        if re.search(r"\d", self.password):
            self.score += 1
        else:
            self.feedback.append("Add at least one digit.")

    def check_special_characters(self):
        if re.search(r"[!@#$%^&*(),.?\":{}|<>]", self.password):
            self.score += 2
        else:
            self.feedback.append("Add at least one special character.")

    def evaluate(self) -> PasswordReport:
        self.check_length()
        self.check_uppercase()
        self.check_lowercase()
        self.check_digits()
        self.check_special_characters()

        if self.score <= 2:
            strength = StrengthLevel.VERY_WEAK
        elif self.score <= 4:
            strength = StrengthLevel.WEAK
        elif self.score <= 6:
            strength = StrengthLevel.MEDIUM
        elif self.score <= 7:
            strength = StrengthLevel.STRONG
        else:
            strength = StrengthLevel.VERY_STRONG

        return PasswordReport(self.score, strength, self.feedback)


if __name__ == "__main__":
    print("🔐 PASSWORD STRENGTH CHECKER")
    password = getpass("Enter your password: ")

    checker = PasswordChecker(password)
    report = checker.evaluate()

    print("\nStrength Level:", report.strength.value)
    print("Score:", report.score, "/ 8")

    if report.feedback:
        print("\nSuggestions:")
        for suggestion in report.feedback:
            print("-", suggestion)
    else:
        print("Excellent! Your password is strong 💪")