

from src.acc_linkedlist import AccountLinkedList

from tests.t1_sorted_linkedlist import TestSortedLinkedList
from tests.t2_add_user import TestAddUser
from tests.t3_delete_user import TestDeleteUser
import unittest

def main():

    user_input = input("Enter Test Number: ")

    suite = unittest.TestSuite()

    if user_input == "1":
        suite.addTest(TestSortedLinkedList("test_empty_list"))
        suite.addTest(TestSortedLinkedList("test_multiple_users_in_list"))
    elif user_input == "2": 
        suite.addTest(TestAddUser("test_add_empty"))
        suite.addTest(TestAddUser("test_add_multiple"))
        suite.addTest(TestAddUser("test_add_after_deletion"))
    elif user_input == "3":
        suite.addTest(TestDeleteUser("test_delete_first"))
        suite.addTest(TestDeleteUser("test_delete_middle"))
        suite.addTest(TestDeleteUser("test_delete_last"))
    
    runner = unittest.TextTestRunner()
    runner.run(suite)



if __name__ == "__main__":
    main()
