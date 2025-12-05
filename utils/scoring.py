import string

# ---------- Length Scoring ----------

def score_length(password: str) -> int:
    """
    Score based on length:
    < 8  -> 1 point
    8-11 -> 3 points
    >=12 -> 5 points
    """
    length = len(password)
    if length < 8:
        return 1
    elif length < 12:
        return 3
    else:
        return 5


def length_feedback(password: str) -> str:
    length = len(password)
    if length < 8:
        return "Too short (less than 8 characters)."
    elif length < 12:
        return "Good length, but could be longer."
    else:
        return "Great length!"


# ---------- Character Variety Scoring ----------

def score_variety(password: str) -> (int, list):
    """
    Check what types of characters are used.
    Each category present gives +2 points (max 8).
    Missing categories add feedback messages.
    """
    score = 0
    feedback = []

    lower = any(c.islower() for c in password)
    upper = any(c.isupper() for c in password)
    digit = any(c.isdigit() for c in password)
    symbol = any(c in string.punctuation for c in password)

    if lower:
        score += 2
    else:
        feedback.append("Add some lowercase letters.")

    if upper:
        score += 2
    else:
        feedback.append("Add some uppercase letters.")

    if digit:
        score += 2
    else:
        feedback.append("Add some digits.")

    if symbol:
        score += 2
    else:
        feedback.append("Add some symbols (e.g. !,@,#,?).")

    return score, feedback


# ---------- Common Password Check ----------

COMMON_PASSWORDS = {
    "password", "123456", "12345678", "123456789", "qwerty",
    "abc123", "letmein", "admin", "welcome", "iloveyou",
    "1234567890", "12345", "password1", "000000"
}


def check_common_password(password: str) -> (bool, str | None):
    """
    Check if the password is in a small list of very common passwords.
    """
    if password.lower() in COMMON_PASSWORDS:
        return True, "This is a very common and easily guessable password."
    return False, None


# ---------- Overall Strength ----------

def total_score(password: str) -> (int, str, list):
    """
    Combine all checks into a total score and strength label.
    Returns:
      total_points, strength_label, feedback_list
    """

    if not password:
        return 0, "Very Weak", ["Password cannot be empty."]

    length_score = score_length(password)
    variety_score, variety_fb = score_variety(password)
    is_common, common_msg = check_common_password(password)

    total = length_score + variety_score  # Max 5 + 8 = 13
    feedback = []

    # Add length feedback
    feedback.append(length_feedback(password))

    # Add variety feedback (only if something missing)
    feedback.extend(variety_fb)

    # Penalize if it's a common password
    if is_common:
        total = max(0, total - 5)  # reduce score
        feedback.append(common_msg)

    # Determine strength label
    if total <= 4:
        strength = "Very Weak"
    elif total <= 7:
        strength = "Weak"
    elif total <= 10:
        strength = "Medium"
    else:
        strength = "Strong"

    return total, strength, feedback
