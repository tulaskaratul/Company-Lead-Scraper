def normalize(records):
    out = []
    for r in records:
        out.append({
            "company": r.get("company"),
            "emails": ", ".join(r.get("emails", [])),
            "phones": ", ".join(r.get("phones", [])),
            "source": r.get("source"),
            "status": r.get("status"),
            "error": r.get("error")
        })
    return out
