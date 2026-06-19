class NewBankAccount:
    transaction_fee = 3000

class BankAccount:
    # Khởi tạo class attribute
    bank_name = "Vietcombank"
    transaction_fee = 2000
    
    # Khởi tạo instance attribute
    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.__account_name = account_name
        
        self.__balance = 0
        
    @property
    def balance(self):
        return self.__balance
    
    @property
    def account_name(self):
        return self.__account_name
    
    @account_name.setter
    def account_name(self, value: str):
        self.__account_name = value.strip().upper()
        
    def deposit(self, amount):
        self.__balance += amount
        
    def with_draw(self, amount):
        if (amount + BankAccount.transaction_fee > self.__balance):
            raise ValueError("Lỗi không đủ số dư")
        
        self.__balance -= amount + BankAccount.transaction_fee
        
    def display_info(self):
        print(f"Tên ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư: {self.__balance}")
    
    # @classmethod
    # def update_transaction_fee(cls, new_fee):
    #     cls.transaction_fee = new_fee
        
    # def update_transaction_fee(self, new_fee):
    #     self.transaction_fee = new_fee
    
    # @staticmethod
    # def update_transaction_fee(new_fee):
    #     BankAccount.transaction_fee = new_fee
    
user_1 = BankAccount(1234, "Nguyễn Văn A")
user_2 = BankAccount(3456, "Nguyễn Văn B")

# print(user_1.balance)
# print(user_1.account_name)
# user_1.account_name = "Trần Thị B"
# print(user_1.account_name)

print(user_1.transaction_fee)
print(user_2.transaction_fee)
user_1.update_transaction_fee(5000)
print(user_1.transaction_fee)
print(user_2.transaction_fee)

# NewBankAccount.update_transaction_fee(8000)
# NewBankAccount.transaction_fee