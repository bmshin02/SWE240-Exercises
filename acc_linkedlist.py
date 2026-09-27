class AccountLinkedList:
    class Account:
        def __init__(self, next, prev, user_id, name, address, ssn, init_deposit):
            self.next = next
            self.prev = prev 
            self.user_id = user_id
            self.name = name
            self.address = address
            self.ssn = ssn
            self.init_deposit = init_deposit

        def print_acc(self):
            print(f"User ID: {self.user_id}")
            print(f"Name: {self.name}")
            print(f"Address: {self.address}")
            print(f"SSN: {self.ssn}")
            print(f"Initial Deposit: {self.init_deposit}")
            

    def __init__(self): 
        # create empty list with sentinels
        self.head = self.Account(None, None, None, None, None, None, None)
        self.tail = self.Account(None, None, None, None, None, None, None)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def add_user(self, name, address, ssn, init_deposit): 
        acc = self.Account(None, None, -1, name, address, ssn, init_deposit)

        # temp 
        acc.user_id = self.size

        if self.size == 0:
            self.head.next = acc
            self.size += 1

    def print_list(self):
        # empty check
        if self.size == 0: 
            print(f"List is empty")
            return
        
        current = self.head

        # continue until you reach tail which has None in next
        while current.next:
            current = current.next
            current.print_acc()



