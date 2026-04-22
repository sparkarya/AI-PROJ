def validate(query):
    if not query or len(query.strip()) < 3:
        return False, "Query too short"

    if "hack" in query.lower():
        return False, "Invalid query"

    return True, ""