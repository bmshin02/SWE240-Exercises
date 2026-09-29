import unittest
from src.acc_linkedlist import AccountLinkedList

class TestGetMedian(unittest.TestCase):
    def test_median_empty(self):
        bank = AccountLinkedList()

        expected_median = 0

        actual_median = bank.get_median_id()
        self.assertEqual(expected_median, actual_median)

    def test_median_small_population(self):
        bank = AccountLinkedList()

        # (name, address, ssn, init_deposit)
        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 2

        expected_median = 1

        actual_median = bank.get_median_id()
        self.assertEqual(expected_median, actual_median)

    def test_median_even_population(self):
        bank = AccountLinkedList()

        # (name, address, ssn, init_deposit)
        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 2
        bank.add_user("Riley Brooks", "82 Elm Street", "000-00-0007", 425) # 3

        expected_median = 1.5

        actual_median = bank.get_median_id()
        self.assertEqual(expected_median, actual_median)

    def test_median_single_population(self):
        bank = AccountLinkedList()
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0

        expected_median = 0

        actual_median = bank.get_median_id()
        self.assertEqual(expected_median, actual_median)

    def test_median_with_deletion(self):
        bank = AccountLinkedList()
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 2
        bank.add_user("Taylor Morgan", "27 Cedar Road", "000-00-0004", 900)     # 3
        bank.add_user("Sam Rivera", "65 Birch Drive", "000-00-0005", 300)       # 4
        bank.add_user("Casey Patel", "14 Willow Court", "000-00-0006", 1500)    # 5
        bank.add_user("Riley Brooks", "82 Elm Street", "000-00-0007", 425)      # 6

        bank.delete_user(1)
        bank.delete_user(4)
        bank.delete_user(6)

        expected_list = [
            [0, "Alex Carter", "12 Maple Lane", "000-00-0001", 500],
            [2, "Jordan Lee", "93 Pine Avenue", "000-00-0003", 750],
            [3, "Taylor Morgan", "27 Cedar Road", "000-00-0004", 900],
            [5, "Casey Patel", "14 Willow Court", "000-00-0006", 1500]
        ]

        actual_list = bank.generate_list()
        self.assertEqual(expected_list, actual_list)

        expected_median = 2.5

        actual_median = bank.get_median_id()
        self.assertEqual(expected_median, actual_median)
