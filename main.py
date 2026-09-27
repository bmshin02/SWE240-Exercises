from src.acc_linkedlist import AccountLinkedList


def main():
    Bank = AccountLinkedList()

    # Account(name, address, ssn, init_deposit)
    Bank.print_list()
    Bank.add_user("Alex Carter", "12 Maple Lane", "000-00-0001", 500)
    Bank.add_user("Maya Chen", "48 Oak Street", "000-00-0002", 1200)
    Bank.add_user("Jordan Lee", "93 Pine Avenue", "000-00-0003", 750)
    Bank.add_user("Sam Rivera", "27 Cedar Road", "000-00-0004", 250)
    Bank.add_user("Taylor Brooks", "65 Elm Drive", "000-00-0005", 3000)

    Bank.delete_user(3)
    Bank.print_list()



if __name__ == "__main__":
    main()
