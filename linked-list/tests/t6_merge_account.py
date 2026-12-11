import unittest
from src.acc_linkedlist import AccountLinkedList

class TestMergeAccount(unittest.TestCase):
    def test_merge_acc_possible(self):
        bank = AccountLinkedList()

        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 400) # 2
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 3

        bank.merge_accounts(2, 3)

        expected_list = [
            [0, "Alex Carter", "12 Maple Lane", "000-00-0001", 500],
            [1, "Maya Chen", "48 Oak Street", "000-00-0002", 1200],
            [2, "Jordan Lee", "93 Pine Avenue", "000-00-0003", 1150]
        ]

        actual_list = bank.generate_list()
        self.assertEqual(expected_list, actual_list)

    def test_merge_acc_impossible(self):
        bank = AccountLinkedList()

        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 400) # 2
        bank.add_user("Jordan Lee", "43 Wine Avenue", "000-00-0005", 750) # 3

        bank.merge_accounts(2, 3)

        expected_list = [
            [0, "Alex Carter", "12 Maple Lane", "000-00-0001", 500],
            [1, "Maya Chen", "48 Oak Street", "000-00-0002", 1200],
            [2, "Jordan Lee", "93 Pine Avenue", "000-00-0003", 400],
            [3, "Jordan Lee", "43 Wine Avenue", "000-00-0005", 750]
        ]

        actual_list = bank.generate_list()
        self.assertEqual(expected_list, actual_list)

    def test_merge_acc_with_nonexistent(self):
        bank = AccountLinkedList()

        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 400) # 2
        bank.add_user("Jordan Lee", "43 Wine Avenue", "000-00-0005", 750) # 3

        bank.merge_accounts(2, 5)

        expected_list = [
            [0, "Alex Carter", "12 Maple Lane", "000-00-0001", 500],
            [1, "Maya Chen", "48 Oak Street", "000-00-0002", 1200],
            [2, "Jordan Lee", "93 Pine Avenue", "000-00-0003", 400],
            [3, "Jordan Lee", "43 Wine Avenue", "000-00-0005", 750]
        ]

        actual_list = bank.generate_list()
        # list should remain the same
        self.assertEqual(expected_list, actual_list)
        

    def test_merge_acc_with_self(self):
        bank = AccountLinkedList()

        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 400) # 2
        bank.add_user("Jordan Lee", "43 Wine Avenue", "000-00-0005", 750) # 3

        bank.merge_accounts(2, 2)

        expected_list = [
            [0, "Alex Carter", "12 Maple Lane", "000-00-0001", 500],
            [1, "Maya Chen", "48 Oak Street", "000-00-0002", 1200],
            [2, "Jordan Lee", "93 Pine Avenue", "000-00-0003", 400],
            [3, "Jordan Lee", "43 Wine Avenue", "000-00-0005", 750]
        ]

        # list should remain the same
        actual_list = bank.generate_list()
        self.assertEqual(expected_list, actual_list)
