USERS = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"},
]
QUERY = "SELECT id, name FROM USERS WHERE id = ?"


def mock_query(query, user_id):
    # The mock treats user_id as a value, not as part of the query.
    if query != QUERY:
        return []
    return [user for user in USERS if str(user["id"]) == user_id]


def get_user_by_id(user_id):
    return mock_query(QUERY, user_id)


if __name__ == "__main__":
    print(get_user_by_id("' OR '1'='1' --"))
