def normalize(records):
    normalized = []

    for r in records:
        normalized.append({
            "company": r.get("company"),
            "emails": ", ".join(r.get("emails", [])),
            "phones": ", ".join(r.get("phones", [])),
            "source": r.get("source"),
            "status": r.get("status"),
            "error": r.get("error")
        })

    return normalized
