USERS = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"},
]


def mock_query(query):
    # This only simulates the effect of the injection; it doesn't run SQL.
    if "OR '1'='1'" in query:
        return USERS.copy()

    try:
        user_id = query.split("WHERE id = '", 1)[1].split("'", 1)[0]
    except IndexError:
        return []

    return [user for user in USERS if str(user["id"]) == user_id]


def get_user_by_id(user_id):
    query = "SELECT id, name FROM USERS WHERE id = '" + user_id + "'"
    return mock_query(query)


if __name__ == "__main__":
    print(get_user_by_id("' OR '1'='1' --"))
