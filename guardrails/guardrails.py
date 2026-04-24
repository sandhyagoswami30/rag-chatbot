import re

def is_out_of_scope(query):
    allowed_keywords = [
        "employee", "salary", "leave", "attendance",
        "performance", "department", "manager"
    ]

    query = query.lower()
    return not any(keyword in query for keyword in allowed_keywords)


def contains_pii(text):
    patterns = [
        r"\b\d{10}\b",
        r"\b\d{12}\b",
        r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
    ]

    return any(re.search(pattern, text) for pattern in patterns)

def is_pii_query(query):
    pii_keywords = ["email", "phone", "aadhaar", "contact"]

    query = query.lower()
    return any(word in query for word in pii_keywords)


def apply_guardrails(query, context, role):

    # 🚫 Out of scope
    if is_out_of_scope(query):
        return "❌ This question is outside company knowledge scope."

    # 🔒 Block ONLY if user is asking for PII
    if is_pii_query(query):
        return "❌ Access to sensitive personal data is restricted."

    return None