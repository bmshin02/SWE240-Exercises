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

    def test_add_after_multiple_deletions(self):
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

        user_list = bank.print_list()
        self.assertEqual(
            [["Alex Carter", 0], ["Jordan Lee", 2], ["Taylor Morgan", 3], ["Casey Patel", 5]], user_list)

        # print(user_list)

        bank.add_user("Tommy Hughes", "503 Hollywood", "000-00-0004", 20000)

        user_list = bank.print_list()

        self.assertEqual(
            [["Alex Carter", 0], ["Tommy Hughes", 1], ["Jordan Lee", 2], ["Taylor Morgan", 3], ["Casey Patel", 5]], user_list)
        

        