class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, name):
        if not name.strip().upper():
            print("Tên tài khoản không được để trống")
            return
        self._account_name = name.strip().upper()

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            print(f"Phí giao dịch hiện tại vẫn là {cls.transaction_fee:,} VND")
            return
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        total_deduction = amount + BankAccount.transaction_fee
        if self.__balance < total_deduction:
            print(
                "Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return
        self.__balance -= total_deduction
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")

    def display_info(self):
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.__balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


def open_new_account():
    print("\n--- MỞ TÀI KHOẢN MỚI ---")
    acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
    if not BankAccount.validate_account_number(acc_num):
        print("Số tài khoản không hợp lệ!")
        print("Số tài khoản phải gồm đúng 10 chữ số.")
        return None
    acc_name = input("Nhập tên chủ tài khoản: ")
    current_account = BankAccount(acc_num, acc_name)
    if current_account.account_name:
        print("Mở tài khoản thành công!")
        print(f"Số tài khoản: {current_account.account_number}")
        print(f"Tên chủ tài khoản: {current_account.account_name}")
        return current_account
    return None


def show_info(current_account):
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("\n--- THÔNG TIN TÀI KHOẢN ---")
    current_account.display_info()


def handle_transaction(current_account):
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    print("1. Nạp tiền")
    print("2. Rút tiền")
    sub_choice = input("Chọn loại giao dịch (1-2): ").strip()

    try:
        amount = int(input("Nhập số tiền giao dịch: "))
    except ValueError:
        print("Số tiền nhập vào phải là một số nguyên hợp lệ.")
        return

    if sub_choice == "1":
        current_account.deposit(amount)
    elif sub_choice == "2":
        current_account.withdraw(amount)
    else:
        print("Lựa chọn loại giao dịch không hợp lệ.")
    print(f"Số dư mới: {current_account.balance:,} VND")


def update_acc_name(current_account):
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
    new_name = input("Nhập tên mới: ")
    old_name = current_account.account_name
    current_account.account_name = new_name
    if current_account.account_name != old_name and current_account.account_name == new_name.strip().upper():
        print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")


def change_fee():
    print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
    try:
        new_fee = int(input("Nhập phí giao dịch mới: "))
        BankAccount.update_transaction_fee(new_fee)
    except ValueError:
        print("Phí giao dịch phải là một số nguyên hợp lệ.")


def main():
    current_account = None
    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            current_account = open_new_account()
        elif choice == "2":
            show_info(current_account)
        elif choice == "3":
            handle_transaction(current_account)
        elif choice == "4":
            update_acc_name(current_account)
        elif choice == "5":
            change_fee()
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 6!")


if __name__ == "__main__":
    main()
