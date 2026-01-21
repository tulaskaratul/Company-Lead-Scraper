import re

PHONE_REGEX = r"\+?\d[\d\s\-()]{7,}"

def extract_phones(text):
    return list(set(re.findall(PHONE_REGEX, text)))
