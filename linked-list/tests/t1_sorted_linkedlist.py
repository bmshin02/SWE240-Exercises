import unittest
from src.acc_linkedlist import AccountLinkedList

class TestSortedLinkedList(unittest.TestCase):
    def test_empty_list(self):
        bank = AccountLinkedList()
        self.assertIsNone(bank.head)

    def test_multiple_users_in_list(self):
        bank = AccountLinkedList()
        
        # (name, address, ssn, init_deposit)
        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 2

        expected_list = [[0, "Alex Carter", "12 Maple Lane", "000-00-0001", 500], 
                         [1, "Maya Chen", "48 Oak Street", "000-00-0002", 1200], 
                         [2, "Jordan Lee", "93 Pine Avenue", "000-00-0003", 750]]

        actual_list = bank.generate_list() 

        self.assertEqual(expected_list, actual_list)
