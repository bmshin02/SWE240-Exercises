class AccountLinkedList:
    class Account:
        def __init__(self, next, prev, name, address, ssn, init_deposit):
            self.next = next
            self.prev = prev 
            self.name = name
            self.address = address
            self.ssn = ssn
            self.init_deposit = init_deposit

    def __init__(self): 
        self.head = self.Account(None, None, None, None, None, None)
        self.tail = self.Account(None, None, None, None, None, None)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0