def extract_address(text):
    keywords = ["street", "road", "sector", "india"]
    lines = text.split(".")
    return [l.strip() for l in lines if any(k in l.lower() for k in keywords)]
