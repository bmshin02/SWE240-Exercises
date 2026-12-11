from tests.t1_sorted_linkedlist import TestSortedLinkedList
from tests.t2_add_user import TestAddUser
from tests.t3_delete_user import TestDeleteUser
from tests.t4_pay_user_to_user import TestPayUserToUser
from tests.t5_get_median import TestGetMedian
from tests.t6_merge_account import TestMergeAccount
from tests.t7_merge_bank import TestMergeBank
import unittest
from pathlib import Path

def main():

    user_input = input("Enter Test Number (1-7), or 'all' to run every test: ").strip().lower()

    suite = unittest.TestSuite()

    if user_input == "all":
        test_directory = Path(__file__).resolve().parent / "tests"
        suite = unittest.defaultTestLoader.discover(str(test_directory), pattern="t*.py")
    elif user_input == "1":
        suite.addTest(TestSortedLinkedList("test_empty_list"))
        suite.addTest(TestSortedLinkedList("test_multiple_users_in_list"))
    elif user_input == "2": 
        suite.addTest(TestAddUser("test_add_empty"))
        suite.addTest(TestAddUser("test_add_multiple"))
        suite.addTest(TestAddUser("test_add_after_deletion"))
        suite.addTest(TestAddUser("test_add_after_multiple_deletions"))
    elif user_input == "3":
        suite.addTest(TestDeleteUser("test_delete_only_account"))
        suite.addTest(TestDeleteUser("test_delete_first"))
        suite.addTest(TestDeleteUser("test_delete_middle"))
        suite.addTest(TestDeleteUser("test_delete_last"))
        suite.addTest(TestDeleteUser("test_delete_same_index"))
        suite.addTest(TestDeleteUser("test_delete_then_add"))
    elif user_input == "4":
        suite.addTest(TestPayUserToUser("test_user_to_user_possible"))
        suite.addTest(TestPayUserToUser("test_user_to_user_impossible"))
        suite.addTest(TestPayUserToUser("test_user_to_user_invalid"))
    elif user_input == "5":
        suite.addTest(TestGetMedian("test_median_empty"))
        suite.addTest(TestGetMedian("test_median_small_population"))
        suite.addTest(TestGetMedian("test_median_even_population"))
        suite.addTest(TestGetMedian("test_median_single_population"))
        suite.addTest(TestGetMedian("test_median_with_deletion"))
    elif user_input == "6":
        suite.addTest(TestMergeAccount("test_merge_acc_possible"))
        suite.addTest(TestMergeAccount("test_merge_acc_impossible"))
        suite.addTest(TestMergeAccount("test_merge_acc_with_nonexistent"))
        suite.addTest(TestMergeAccount("test_merge_acc_with_self"))
    elif user_input == "7": 
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestMergeBank)
    else:
        print("Invalid selection. Enter 1-7 or 'all'.")
        return
        

    runner = unittest.TextTestRunner()
    runner.run(suite)



if __name__ == "__main__":
    main()
