from mock_db import QUERY, parameterized_query


def get_user_by_id(user_id):
    return parameterized_query(QUERY, user_id)


if __name__ == "__main__":
    print(get_user_by_id("' OR '1'='1' --"))
