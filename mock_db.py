USERS = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"},
]
QUERY = "SELECT id, name FROM USERS WHERE id = ?"


def vulnerable_query(query):
    # This simulates the injection result; it doesn't run SQL.
    if "OR '1'='1'" in query:
        return USERS.copy()

    try:
        user_id = query.split("WHERE id = '", 1)[1].split("'", 1)[0]
    except IndexError:
        return []

    return [user for user in USERS if str(user["id"]) == user_id]


def parameterized_query(query, user_id):
    if query != QUERY:
        return []
    return [user for user in USERS if str(user["id"]) == user_id]
