import math

class AccountLinkedList:
    class Account:
        def __init__(self, next, prev, user_id, name, address, ssn, deposit):
            self.next = next
            self.prev = prev
            self.user_id = user_id
            self.name = name
            self.address = address
            self.ssn = ssn
            self.balance = deposit

        def print_acc(self):
            print("------------")
            print(f"User ID: {self.user_id}")
            print(f"Name: {self.name}")
            print(f"Address: {self.address}")
            print(f"SSN: {self.ssn}")
            print(f"Balance: {self.balance}")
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
            self.tail = acc
        elif self.head.user_id > 0:
            acc.user_id = 0
            acc.next = self.head
            self.head.prev = acc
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
                        return acc
                    
                current = current.next

            # Append after the largest existing ID.
            acc.user_id = current.user_id + 1
            acc.prev = current
            self.tail = acc
            current.next = acc
        self.size += 1
        return acc

    def delete_user(self, user_id):
        acc = self.find_user(user_id)
        if not acc:
            print(f"[delete_user] could not find user {user_id}")
            return

        if acc.prev:
            acc.prev.next = acc.next
        else:
            self.head = acc.next

        if acc.next:
            acc.next.prev = acc.prev
        else:
            self.tail = acc.prev

        acc.delete()

        self.size -= 1
        # print(f"[delete_user] successfully deleted")
        return

    def pay_user_to_user(self, payer_id, payee_id, amount):
        if amount <= 0:
            print(f"Amount is 0 or negative")
            return 
        
        payer = self.find_user(payer_id)
        payee = self.find_user(payee_id)

        if not payer or not payee:
            print(f"Could not find users with {payer_id} or {payee_id}")
            return

        balance = payer.balance - amount

        if balance < 0: 
            print(f"{payer.name} does not have enough money.")
            return

        payer.balance = balance
        payee.balance += amount

        # payer.print_acc()
        # payee.print_acc()
    
    def get_median_id(self):
        if self.size == 0:
            print("List size is 0")
            return 0

        mid_index = math.ceil(self.size / 2)

        current = self.head
        for i in range(mid_index - 1):
            current = current.next
        median = current.user_id

        if self.isEven(self.size):
            median = (median + current.next.user_id) / 2
            # print(median)

        return median

    def merge_accounts(self, id1, id2):
        acc1 = self.find_user(id1)
        acc2 = self.find_user(id2)

        if id1 == id2:
            print("IDs are the equal. Cannot merge to itself")
            return

        if not acc1 or not acc2: 
            print("Cannot find accounts")
            return

        if (self.is_same_user(acc1, acc2)):
            merged_acc, temp_acc = self.acc_compare_id(acc1, acc2)

            merged_acc.balance = acc1.balance + acc2.balance
            self.delete_user(temp_acc.user_id)
            
        else:
            print("Cannot merge accounts")

    def merge_banks(self, bank1, bank2):
        merged_bank = AccountLinkedList()

        largest_existing_id = max(
            bank1.tail.user_id if bank1.tail else -1,
            bank2.tail.user_id if bank2.tail else -1
        )
        next_id = largest_existing_id + 1

        b1_curr = bank1.head
        b2_curr = bank2.head

        while b1_curr or b2_curr:
            acc = None
            if b1_curr and b2_curr:
                if b1_curr.user_id == b2_curr.user_id:
                    merged_bank.add_user_with_id(b1_curr.name, b1_curr.address, b1_curr.ssn, b1_curr.balance, b1_curr.user_id)
                    # Reassign bank2's conflict; insertion keeps the result sorted.
                    merged_bank.add_user_with_id(b2_curr.name, b2_curr.address, b2_curr.ssn, b2_curr.balance, next_id)
                    next_id += 1
                    b1_curr = b1_curr.next
                    b2_curr = b2_curr.next
                elif b1_curr.user_id < b2_curr.user_id:
                    acc = b1_curr
                    b1_curr = b1_curr.next
                elif b1_curr.user_id > b2_curr.user_id:
                    acc = b2_curr
                    b2_curr = b2_curr.next

            elif b1_curr:
                acc = b1_curr
                b1_curr = b1_curr.next

            elif b2_curr:
                acc = b2_curr
                b2_curr = b2_curr.next
            # Equal IDs were already copied above; other branches select one account.
            if acc is not None:
                merged_bank.add_user_with_id(
                    acc.name, acc.address, acc.ssn, acc.balance, acc.user_id
                )

        return merged_bank

    ## HELPER FUNCTIONS
    def is_same_user(self, acc1, acc2):
        if acc1.name == acc2.name and acc1.address == acc2.address and acc1.ssn == acc2.ssn:
            return True
        return False

    def find_user(self, id):
        current = self.head
        while current: 
            if current.user_id == id:
                return current
            current = current.next
        print("ID does not exist")

    def is_empty(self):
        return self.size == 0

    # for testing
    def generate_list(self):
        # empty check
        if self.size == 0: 
            print(f"List is empty")
            return

        user_list = []
        current = self.head

        while current:
            # current.print_acc()
            user_list.append([
                              current.user_id,
                              current.name, 
                              current.address,
                              current.ssn,
                              current.balance])
            current = current.next

        return user_list

    def isEven(self, num):
        remainder = num % 2
        if remainder == 0: 
            return True
        else:
            return False

    # return smaller, greater
    def acc_compare_id(self, acc1, acc2):
        if not acc1 or not acc2: 
            print("Accounts do not exist")
            return
        
        if acc1.user_id > acc2.user_id:
            return acc2, acc1
        elif acc1.user_id <= acc2.user_id: 
            return acc1, acc2

    def is_acc_id_same(self, acc1, acc2):
        return acc1.user_id == acc2.user_id






    def add_user_with_id(self, name, address, ssn, init_deposit, user_id): 
        acc = self.Account(None, None, -1, name, address, ssn, init_deposit)
        acc.user_id = user_id

        if self.is_empty(): 
            self.head = acc
            self.tail = acc
        else: 
            current = self.head
            while current:
                # when we reach a point where current is greater, place acc before current
                if current.user_id > acc.user_id:
                    if current.prev:
                        current.prev.next = acc
                    else:
                        self.head = acc
                    acc.prev = current.prev
                    acc.next = current
                    current.prev = acc
                    self.size += 1
                    return acc
                
                current = current.next

            # current next is null than next is new account
            acc.prev = self.tail
            self.tail.next = acc
            self.tail = acc
        self.size += 1
        return acc
