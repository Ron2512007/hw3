def simple_hash(text):
    value = 5381
    for byte in text.encode("utf-8"):
        value = ((value * 33) ^ byte) & 0xFFFFFFFF
    return f"{value:08x}"


def hashes_equal(first, second):
    return first.lower() == second.lower()


if __name__ == "__main__":
    first = simple_hash("hello")
    second = simple_hash("hello")
    print(first, second, hashes_equal(first, second))
