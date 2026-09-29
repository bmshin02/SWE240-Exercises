import unittest
from src.acc_linkedlist import AccountLinkedList

class TestMergeBank(unittest.TestCase):
    def test_merge_bank_possible(self):
        bank1 = AccountLinkedList()
        bank2 = AccountLinkedList()

        # Note: names, address, ssn, depo were AI generated
        # Bank 1: IDs 0 through 2
        bank1.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank1.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank1.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 2

        # Bank 2: IDs restart at 0, overlapping with Bank 1
        bank2.add_user("Taylor Morgan", "27 Cedar Road", "000-00-0004", 900) # 0
        bank2.add_user("Sam Rivera", "65 Birch Drive", "000-00-0005", 300) # 1
        bank2.add_user("Casey Patel", "14 Willow Court", "000-00-0006", 1500) # 2
        bank2.add_user("Riley Brooks", "82 Elm Street", "000-00-0007", 425) # 3

        merged_bank = AccountLinkedList().merge_banks(bank1, bank2)

        # Preserve existing nonconflicting IDs; reassign Bank 2's conflicts.
        expected_list = [
            [0, "Alex Carter", "12 Maple Lane", "000-00-0001", 500],
            [1, "Maya Chen", "48 Oak Street", "000-00-0002", 1200],
            [2, "Jordan Lee", "93 Pine Avenue", "000-00-0003", 750],
            [3, "Riley Brooks", "82 Elm Street", "000-00-0007", 425],
            [4, "Taylor Morgan", "27 Cedar Road", "000-00-0004", 900],
            [5, "Sam Rivera", "65 Birch Drive", "000-00-0005", 300],
            [6, "Casey Patel", "14 Willow Court", "000-00-0006", 1500]
        ]

        actual_list = merged_bank.generate_list()
        self.assertEqual(expected_list, actual_list)
