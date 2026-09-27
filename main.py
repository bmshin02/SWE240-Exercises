

from src.acc_linkedlist import AccountLinkedList

from tests.t1_sorted_linkedlist import TestSortedLinkedList
import unittest

def main():

    user_input = input("Enter Test Number: ")

    suite = unittest.TestSuite()

    if user_input == "1":
        suite.addTest(TestSortedLinkedList("test_empty_list"))
        suite.addTest(TestSortedLinkedList("test_multiple_users_in_list"))
    
    runner = unittest.TextTestRunner()
    runner.run(suite)



if __name__ == "__main__":
    main()
