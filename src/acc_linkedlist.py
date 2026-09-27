class AccountLinkedList:
    class Account:
        def __init__(self, next, user_id, name, address, ssn, init_deposit):
            self.next = next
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
        self.head = None
        self.tail = None

        self.size = 0

    def add_user(self, name, address, ssn, init_deposit): 
        acc = self.Account(None, -1, name, address, ssn, init_deposit)

        acc.user_id = self.size

        if self.is_empty(): 
            self.head = acc
        else: 
            current = self.head
            while current.next:
        
                current = current.next

            # current next is null than next is new account
            current.next = acc

        self.size += 1

    def delete_user(self, user_id):
        acc, previous = self.find_user(user_id)
        if not acc and previous:
            print("[delete_user] variables are None")

        if acc == self.head:
            self.head = None
        elif acc.next:
            previous.next = acc.next
        else: 
            previous.next = None

        print(f"[delete_user] successfully deleted {acc.name}")
        return

    def find_user(self, id):
        previous = None
        current = self.head
        while current: 
            if current.user_id == id:
                return current, previous 
            previous = current
            current = current.next
        print("Could not find ID")

    def is_empty(self):
        return self.size == 0


    def print_list(self):
        # empty check
        if self.size == 0: 
            print(f"List is empty")
            return
        
        current = self.head

        # continue until you reach tail which has None in next
        while current:
            current.print_acc()
            current = current.next

        



