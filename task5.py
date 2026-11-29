def simple_hash(text):
    value = 5381
    for byte in text.encode("utf-8"):
        value = ((value * 33) ^ byte) & 0xFFFFFFFF
    return f"{value:08x}"


def hashes_equal(first, second):
    return first.lower() == second.lower()
