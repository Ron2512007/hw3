from mock_db import vulnerable_query


def get_user_by_id(user_id):
    query = "SELECT id, name FROM USERS WHERE id = '" + user_id + "'"
    return vulnerable_query(query)


if __name__ == "__main__":
    print(get_user_by_id("' OR '1'='1' --"))
