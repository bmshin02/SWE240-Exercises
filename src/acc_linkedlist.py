class AccountLinkedList:
    class Account:
        def __init__(self, next, prev, user_id, name, address, ssn, deposit):
            self.next = next
            self.prev = prev
            self.user_id = user_id
            self.name = name
            self.address = address
            self.ssn = ssn
            self.deposit = deposit

        def print_acc(self):
            print("------------")
            print(f"User ID: {self.user_id}")
            print(f"Name: {self.name}")
            print(f"Address: {self.address}")
            print(f"SSN: {self.ssn}")
            print(f"Initial Deposit: {self.init_deposit}")
            print("------------")

        def delete(self):
            self.next = None
            self.prev = None
            self = None
            

    def __init__(self): 
        self.head = None
        self.tail = None

        self.size = 0

    def add_user(self, name, address, ssn, init_deposit): 
        acc = self.Account(None, None, -1, name, address, ssn, init_deposit)

        acc.user_id = self.size

        if self.is_empty(): 
            self.head = acc
        else: 
            current = self.head
            while current.next:
                if current.next:
                    diff = current.next.user_id - current.user_id
                    if diff > 1:
                        acc.user_id = current.user_id + 1
                        acc.next = current.next
                        acc.prev = current
                        acc.next.prev = acc
                        current.next = acc
                        self.size += 1
                        return 
                
                current = current.next

            # current next is null than next is new account
            acc.prev = current
            current.next = acc
        self.size += 1

    def delete_user(self, user_id):
        acc = self.find_user(user_id)
        if not acc:
            print("[delete_user] could not find user")
            return

        if acc.prev:
            acc.prev.next = acc.next
        else:
            self.head = acc.next

        if not acc.next:
            acc.prev.next = None

        acc.delete()

        self.size -= 1
        # print(f"[delete_user] successfully deleted")
        return

    def pay_user_to_user(self, payer_id, payee_id, amount):
        payer = self.find_user(payer_id)
        payee = self.find_user(payee_id)

    


    
    ## HELPER FUNCTIONS
    def find_user(self, id):
        if(id > self.size): 
            print("ID does not exist")
            return None
        current = self.head
        while current: 
            if current.user_id == id:
                return current
            current = current.next
        print("ID does not exist")

    def is_empty(self):
        return self.size == 0


    def print_list(self):
        # empty check
        if self.size == 0: 
            print(f"List is empty")
            return

        user_list = []
        current = self.head

        while current:
            # current.print_acc()
            user_list.append([current.name, current.user_id])
            current = current.next

        return user_list



