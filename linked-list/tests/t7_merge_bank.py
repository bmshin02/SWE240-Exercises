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



        # # Preserve existing nonconflicting IDs; reassign Bank 2's conflicts.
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

    def make_bank(self, ids, label):
        bank = AccountLinkedList()
        for user_id in ids:
            bank.add_user_with_id(
                f"{label}-{user_id}", "address", f"{label}-ssn-{user_id}",
                100 + user_id, user_id
            )
        return bank

    def test_conflict_at_largest_id(self):
        bank1 = self.make_bank([0, 8], "A")
        bank2 = self.make_bank([3, 8], "B")

        merged = AccountLinkedList().merge_banks(bank1, bank2)

        self.assertEqual(
            [(row[0], row[1]) for row in merged.generate_list()],
            [(0, "A-0"), (3, "B-3"), (8, "A-8"), (9, "B-8")]
        )
        self.assertEqual(merged.size, 4)
        self.assertEqual(merged.tail.user_id, 9)
        self.assertIsNone(merged.tail.next)

    def test_same_person_accounts_remain_separate(self):
        bank1 = AccountLinkedList()
        bank2 = AccountLinkedList()
        bank1.add_user("Alex", "address", "same-ssn", 100)
        bank2.add_user("Alex", "address", "same-ssn", 250)

        merged = AccountLinkedList().merge_banks(bank1, bank2)

        self.assertEqual(merged.generate_list(), [
            [0, "Alex", "address", "same-ssn", 100],
            [1, "Alex", "address", "same-ssn", 250]
        ])

    def test_repeated_merge_has_same_result(self):
        bank1 = self.make_bank([0, 4], "A")
        bank2 = self.make_bank([0, 7], "B")
        merger = AccountLinkedList()

        first = merger.merge_banks(bank1, bank2)
        second = merger.merge_banks(bank1, bank2)

        expected = [(0, "A-0"), (4, "A-4"), (7, "B-7"), (8, "B-0")]
        for merged in (first, second):
            self.assertEqual(
                [(row[0], row[1]) for row in merged.generate_list()], expected
            )
        self.assertIsNot(first.head, second.head)
        first.head.balance = 999
        self.assertEqual(second.head.balance, 100)
        self.assertEqual(bank1.head.balance, 100)

    def test_merge_result_can_be_merged_again(self):
        bank1 = self.make_bank([0, 2], "A")
        bank2 = self.make_bank([0, 3], "B")
        bank3 = self.make_bank([2, 10], "C")
        merger = AccountLinkedList()

        first = merger.merge_banks(bank1, bank2)
        merged = merger.merge_banks(first, bank3)

        self.assertEqual(
            [(row[0], row[1]) for row in merged.generate_list()],
            [(0, "A-0"), (2, "A-2"), (3, "B-3"), (4, "B-0"),
             (10, "C-10"), (11, "C-2")]
        )
        self.assertEqual(merged.size, 6)
        backward_ids = []
        current = merged.tail
        while current:
            backward_ids.append(current.user_id)
            current = current.prev
        self.assertEqual(backward_ids, [11, 10, 4, 3, 2, 0])
