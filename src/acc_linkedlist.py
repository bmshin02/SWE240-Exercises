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

            # current next is null than next is new account
            acc.prev = current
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

        acc.delete()

        self.size -= 1
        # print(f"[delete_user] successfully deleted")
        return

    def pay_user_to_user(self, payer_id, payee_id, amount):
        if amount < 0: 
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
        if not bank1 and not bank2:
            print("Banks do not exist")
            return

        self = AccountLinkedList()
        bank1_curr = bank1.head
        bank2_curr = bank2.head

        i, j = 0

        while bank1_curr or bank2_curr:
            if bank1_curr and bank2_curr:
                if self.is_acc_id_same(bank1_curr, bank2_curr):
                    # copy acc information and retain ID of first bank account
                    self.dupe_acc_to_bank(self, bank1_curr) 
                    # copy acc information and make new ID of second bank account
                    self.add_user(bank2_curr.name, bank2_curr.address, bank2_curr.ssn, bank2_curr.balance)

            # if bank1_curr.user_id == bank2_curr.user_id:
            #     return
            # if i < bank1_size:
            #     return
            # if j < bank2_size:
            #     return

            bank1_curr = bank1_curr.next
            bank2_curr = bank2_curr.next
        
        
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

    # return smaller, greater, isSame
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


    def dupe_acc_to_bank(self, bank, acc):
        return