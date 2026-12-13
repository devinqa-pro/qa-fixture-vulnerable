PUBLIC_FIELDS = ("event", "timestamp", "status")


def public_record(record):
    return {field: record[field] for field in PUBLIC_FIELDS if field in record}
