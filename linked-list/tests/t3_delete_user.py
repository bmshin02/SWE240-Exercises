import unittest
from src.acc_linkedlist import AccountLinkedList

class TestDeleteUser(unittest.TestCase):

    def test_delete_only_account(self):
        bank = AccountLinkedList()
        
        # (name, address, ssn, init_deposit)
        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.delete_user(0)

        self.assertIsNone(bank.head)

    def test_delete_first(self):
        bank = AccountLinkedList()

        # (name, address, ssn, init_deposit)
        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 2

        user = bank.head
        self.assertEqual(user.name, "Alex Carter")
        self.assertEqual(user.user_id, 0)

        bank.delete_user(0)

        expected_list = [
            [1, "Maya Chen", "48 Oak Street", "000-00-0002", 1200],
            [2, "Jordan Lee", "93 Pine Avenue", "000-00-0003", 750]
        ]

        actual_list = bank.generate_list()
        
        self.assertEqual(expected_list, actual_list)

    def test_delete_middle(self):
        bank = AccountLinkedList()

        # (name, address, ssn, init_deposit)
        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 2

        user = bank.find_user(1)
        self.assertEqual(user.name, "Maya Chen")
        self.assertEqual(user.user_id, 1)

        bank.delete_user(1)

        expected_list = [
            [0, "Alex Carter", "12 Maple Lane", "000-00-0001", 500],
            [2, "Jordan Lee", "93 Pine Avenue", "000-00-0003", 750]
        ]
        
        actual_list = bank.generate_list()
        self.assertEqual(expected_list, actual_list)

    def test_delete_last(self):
        bank = AccountLinkedList()

        # (name, address, ssn, init_deposit)
        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 2

        user = bank.find_user(2)
        self.assertEqual(user.name, "Jordan Lee")
        self.assertEqual(user.user_id, 2)

        bank.delete_user(2)

        expected_list = [
            [0, "Alex Carter", "12 Maple Lane", "000-00-0001", 500],
            [1, "Maya Chen", "48 Oak Street", "000-00-0002", 1200]
        ]

        actual_list = bank.generate_list()
        self.assertEqual(expected_list, actual_list)

    def test_delete_same_index(self):
        bank = AccountLinkedList()

        # (name, address, ssn, init_deposit)
        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 2

        user = bank.find_user(2)
        self.assertEqual(user.name, "Jordan Lee")
        self.assertEqual(user.user_id, 2)

        bank.delete_user(2)

        expected_list = [
            [0, "Alex Carter", "12 Maple Lane", "000-00-0001", 500],
            [1, "Maya Chen", "48 Oak Street", "000-00-0002", 1200]
        ]

        actual_list = bank.generate_list()
        self.assertEqual(expected_list, actual_list)

        bank.delete_user(2)

        expected_list = [
            [0, "Alex Carter", "12 Maple Lane", "000-00-0001", 500],
            [1, "Maya Chen", "48 Oak Street", "000-00-0002", 1200]
        ]

        actual_list = bank.generate_list()
        self.assertEqual(expected_list, actual_list)

    def test_delete_then_add(self):
        bank = AccountLinkedList()

        # (name, address, ssn, init_deposit)
        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 2

        bank.delete_user(1)
        bank.add_user("Michael Jordan", "93 Wine Avenue", "000-00-0004", 750) # 2

        expected_list = [
            [0, "Alex Carter", "12 Maple Lane", "000-00-0001", 500],
            [1, "Michael Jordan", "93 Wine Avenue", "000-00-0004", 750],
            [2, "Jordan Lee", "93 Pine Avenue", "000-00-0003", 750]
        ]

        actual_list = bank.generate_list()
        self.assertEqual(expected_list, actual_list)
