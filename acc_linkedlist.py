class AccountLinkedList:
    class Account:
        def __init__(self, next, user_id, name, address, ssn, init_deposit):
            self.next = next
            # self.prev = prev 
            self.user_id = user_id
            self.name = name
            self.address = address
            self.ssn = ssn
            self.init_deposit = init_deposit

        def print_acc(self):
            print("------------")
            print(f"User ID: {self.user_id}")
            print(f"Name: {self.name}")
            print(f"Address: {self.address}")
            print(f"SSN: {self.ssn}")
            print(f"Initial Deposit: {self.init_deposit}")
            print("------------")
            

    def __init__(self): 
        # create empty list with sentinels
        self.head = self.Account(None, None, None, None, None, None)
        self.tail = self.Account(None, None, None, None, None, None)
        self.head.next = self.tail
        # self.tail.prev = self.head
        self.size = 0

    def add_user(self, name, address, ssn, init_deposit): 
        acc = self.Account(None, -1, name, address, ssn, init_deposit)

        # temp 
        acc.user_id = self.size

        # if empty
        if self.size == 0:
            self.head.next = acc
            self.size += 1
            return

        print(acc.name)
        # default insertion
        previous = self.head
        current = self.head
        for i in range(0, self.size):
            # fill in empty spots
            previous = current
            current = current.next
            if i != current.user_id:
                temp = current
                previous.next = acc
                acc.next = temp
                self.size += 1
                return

        acc.next = self.tail
        current.next = acc
        self.size += 1
    
    # def delete_user(self, user_id):



    def print_list(self):
        # empty check
        if self.size == 0: 
            print(f"List is empty")
            return
        
        current = self.head.next

        # continue until you reach tail which has None in next
        while current is not self.tail:
            current.print_acc()
            current = current.next

        



