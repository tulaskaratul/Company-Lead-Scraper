def is_valid_record(record):
    return bool(record.get("emails") or record.get("phones"))
