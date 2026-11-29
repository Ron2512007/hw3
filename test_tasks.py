import tempfile
import unittest
from pathlib import Path

import task1
import task2
from task3 import TrojanCalculator
from task4 import MAX_COPIES, make_copy
from task5 import hashes_equal, simple_hash


class SqlTests(unittest.TestCase):
    def test_vulnerable_query_returns_all_users_for_injection(self):
        users = task1.get_user_by_id("' OR '1'='1' --")
        self.assertEqual(len(users), 2)

    def test_vulnerable_query_finds_one_user(self):
        self.assertEqual(task1.get_user_by_id("2")[0]["name"], "Bob")

    def test_fixed_query_treats_injection_as_input(self):
        self.assertEqual(task2.get_user_by_id("' OR '1'='1' --"), [])

    def test_fixed_query_finds_one_user(self):
        self.assertEqual(task2.get_user_by_id("1")[0]["name"], "Alice")


class TrojanHorseTests(unittest.TestCase):
    def test_adds_normally_before_trigger(self):
        calculator = TrojanCalculator()
        self.assertEqual(calculator.add(3, 4), 7)

    def test_sum_of_ten_activates_it(self):
        calculator = TrojanCalculator()
        self.assertEqual(calculator.add(4, 6), 10)
        self.assertTrue(calculator.activated)

    def test_sum_over_ten_activates_it(self):
        calculator = TrojanCalculator()
        self.assertEqual(calculator.add(6, 5), 10)
        self.assertTrue(calculator.activated)

    def test_returns_ten_after_trigger(self):
        calculator = TrojanCalculator()
        calculator.add(4, 6)
        self.assertEqual(calculator.add(7, 8), 10)


class CopyTests(unittest.TestCase):
    def test_copy_is_identical(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "source.py"
            source.write_text("print('copy me')\n", encoding="utf-8")
            copy = make_copy(folder, source)
            self.assertEqual(copy.read_bytes(), source.read_bytes())

    def test_limit_is_five(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "source.py"
            source.write_text("pass\n", encoding="utf-8")
            for _ in range(MAX_COPIES):
                make_copy(folder, source)
            with self.assertRaises(RuntimeError):
                make_copy(folder, source)
            self.assertEqual(len(list(Path(folder).glob("copy_*.py"))), 5)


class HashTests(unittest.TestCase):
    def test_hash_value(self):
        self.assertEqual(simple_hash("hello"), "0a9cede7")

    def test_same_input_has_same_hash(self):
        self.assertEqual(simple_hash("same"), simple_hash("same"))

    def test_different_inputs(self):
        self.assertNotEqual(simple_hash("alpha"), simple_hash("beta"))

    def test_hashes_equal(self):
        self.assertTrue(hashes_equal("ABCD", "abcd"))

    def test_hashes_differ(self):
        self.assertFalse(hashes_equal("abcd", "abce"))


