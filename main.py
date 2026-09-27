from acc_linkedlist import AccountLinkedList


def main():
    Bank = AccountLinkedList()

    # Account(name, address, ssn, init_deposit)
    Bank.add_user("John", "24858 Worf Street", "399-423-5245", 500)

    Bank.print_list()



if __name__ == "__main__":
    main()
