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

        user_list = bank.print_list()
        self.assertEqual([["Alex Carter", 0, 500], ["Maya Chen", 1, 1200], ["Jordan Lee", 2, 1150]], user_list)

    def test_merge_acc_impossible(self):
        bank = AccountLinkedList()

        # Note: names, address, ssn, depo were AI generated
        bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
        bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
        bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 400) # 2
        bank.add_user("Jordan Lee", "43 Wine Avenue", "000-00-0005", 750) # 3
    
        bank.merge_accounts(2, 3)

        user_list = bank.print_list()
        self.assertEqual([["Alex Carter", 0, 500], ["Maya Chen", 1, 1200], ["Jordan Lee", 2, 400], ["Jordan Lee", 3, 750]], user_list)


        
            