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
        acc1 = bank.find_user(1) # maya
        acc2 = bank.find_user(0) # alex
        self.assertEqual(acc1.balance, 700)
        self.assertEqual(acc2.balance, 1000)

    def test_user_to_user_impossible(self):
            bank = AccountLinkedList()
            
            # (name, address, ssn, init_deposit)
            # Note: names, address, ssn, depo were AI generated
            bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500) # 0
            bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200) # 1
            bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750) # 2
    
            # maya pays 500 to alex
            bank.pay_user_to_user(1, 0, 10000000000)
            acc1 = bank.find_user(1) # maya
            acc2 = bank.find_user(0) # alex
            self.assertEqual(acc1.balance, 1200)
            self.assertEqual(acc2.balance, 500)

        