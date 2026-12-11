import unittest
from src.acc_linkedlist import AccountLinkedList

class TestPayUserToUser(unittest.TestCase):
    def test_user_to_user_possible(self):
        bank = AccountLinkedList()

        # (name, address, ssn, init_deposit)
        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 2

        # maya pays 500 to alex
        bank.pay_user_to_user(1, 0, 500)

        expected_list = [
            [0, "Alex Carter", "12 Maple Lane", "000-00-0001", 1000],
            [1, "Maya Chen", "48 Oak Street", "000-00-0002", 700],
            [2, "Jordan Lee", "93 Pine Avenue", "000-00-0003", 750]
        ]

        actual_list = bank.generate_list()
        self.assertEqual(expected_list, actual_list)

    def test_user_to_user_impossible(self):
        bank = AccountLinkedList()

        # (name, address, ssn, init_deposit)
        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 2

        # maya attempts to pay more than her balance to alex
        bank.pay_user_to_user(1, 0, 10000000000)

        expected_list = [
            [0, "Alex Carter", "12 Maple Lane", "000-00-0001", 500],
            [1, "Maya Chen", "48 Oak Street", "000-00-0002", 1200],
            [2, "Jordan Lee", "93 Pine Avenue", "000-00-0003", 750]
        ]

        actual_list = bank.generate_list()
        self.assertEqual(expected_list, actual_list)

    def test_user_to_user_invalid(self):
        bank = AccountLinkedList()

        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1

        # zero amount, negative amount, and a payee that does not exist
        bank.pay_user_to_user(1, 0, 0)
        bank.pay_user_to_user(1, 0, -100)
        bank.pay_user_to_user(1, 5, 100)

        expected_list = [
            [0, "Alex Carter", "12 Maple Lane", "000-00-0001", 500],
            [1, "Maya Chen", "48 Oak Street", "000-00-0002", 1200]
        ]

        actual_list = bank.generate_list()
        self.assertEqual(expected_list, actual_list)
