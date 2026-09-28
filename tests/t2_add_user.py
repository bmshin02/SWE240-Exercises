import unittest
from src.acc_linkedlist import AccountLinkedList

class TestAddUser(unittest.TestCase):
    def test_add_empty(self):
        bank = AccountLinkedList()
        
        # # (name, address, ssn, init_deposit)
        # # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0

        user = bank.head
        self.assertEqual(user.name, "Alex Carter")
        self.assertEqual(user.user_id, 0)

    def test_add_multiple(self):
        bank = AccountLinkedList()
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 2

        user_list = bank.print_list()
        self.assertEqual([["Alex Carter", 0], ["Maya Chen", 1], ["Jordan Lee", 2]], user_list)

    def test_add_after_deletion(self):
        bank = AccountLinkedList()
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 2

        user_list = bank.print_list()
        self.assertEqual([["Alex Carter", 0], ["Maya Chen", 1], ["Jordan Lee", 2]], user_list)

        bank.delete_user(1)

        user_list = bank.print_list()
        self.assertEqual([["Alex Carter", 0], ["Jordan Lee", 2]], user_list)

        bank.add_user("Tommy Hughes", "503 Hollywood", "000-00-0004", 20000)

        user_list = bank.print_list()
        self.assertEqual([["Alex Carter", 0], ["Tommy Hughes", 1], ["Jordan Lee", 2]], user_list)