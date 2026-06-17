class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.__account_name = account_name.strip().upper()
        self.__balance = 0

    # Property chỉ đọc số dư
    @property
    def balance(self):
        return self.__balance

    # Property cho tên tài khoản
    @property
    def account_name(self):
        return self.__account_name

    # Setter cập nhật tên
    @account_name.setter
    def account_name(self, new_name):
        if new_name.strip() == "":
            print("Tên tài khoản không được để trống")
            return

        self.__account_name = new_name.strip().upper()

    # Static Method kiểm tra số tài khoản
    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    # Class Method cập nhật phí giao dịch
    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            return False

        cls.transaction_fee = new_fee
        return True

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False

        self.__balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False

        total_amount = amount + BankAccount.transaction_fee

        if self.__balance < total_amount:
            print(
                "Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch"
            )
            return False

        self.__balance -= total_amount
        return True

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


def main():
    current_account = None

    while True:
        try:
            choice = int(input("""
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
Chọn chức năng (1-6): """))

            match choice:

                case 1:
                    print("\n--- MỞ TÀI KHOẢN MỚI ---")

                    while True:
                        number_bank_account = input(
                            "Nhập số tài khoản 10 chữ số: "
                        )

                        if BankAccount.validate_account_number(
                                number_bank_account):
                            break

                        print("Số tài khoản không hợp lệ!")
                        print("Số tài khoản phải gồm đúng 10 chữ số.")

                    account_new_name = input(
                        "Nhập tên chủ tài khoản: "
                    )

                    current_account = BankAccount(
                        number_bank_account,
                        account_new_name
                    )

                    print("Mở tài khoản thành công!")
                    print(
                        f"Số tài khoản: {current_account.account_number}"
                    )
                    print(
                        f"Tên chủ tài khoản: {current_account.account_name}"
                    )

                case 2:
                    if current_account is None:
                        print("Hệ thống chưa có thông tin tài khoản")
                        print(
                            "Vui lòng mở tài khoản ở Chức năng 1 trước."
                        )
                    else:
                        current_account.display_info()

                case 3:
                    print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")

                    if current_account is None:
                        print("Hệ thống chưa có thông tin tài khoản")
                        print(
                            "Vui lòng mở tài khoản ở Chức năng 1 trước."
                        )
                        continue

                    print("1. Nạp tiền")
                    print("2. Rút tiền")

                    transaction_type = input(
                        "Chọn loại giao dịch (1-2): "
                    ).strip()

                    try:
                        amount = int(
                            input("Nhập số tiền giao dịch: ")
                        )

                        match transaction_type:

                            case "1":
                                if current_account.deposit(amount):
                                    print(
                                        f"Nạp tiền thành công: +{amount:,} VND"
                                    )
                                    print(
                                        f"Số dư mới: {current_account.balance:,} VND"
                                    )

                            case "2":
                                if current_account.withdraw(amount):
                                    print(
                                        f"Rút tiền thành công: -{amount:,} VND"
                                    )
                                    print(
                                        f"Phí giao dịch: {BankAccount.transaction_fee:,} VND"
                                    )
                                    print(
                                        f"Số dư mới: {current_account.balance:,} VND"
                                    )
                                else:
                                    print(
                                        f"Số dư mới: {current_account.balance:,} VND"
                                    )

                            case _:
                                print("Lựa chọn không hợp lệ!")

                    except ValueError:
                        print("Số tiền phải là số nguyên!")

                case 4:
                    print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")

                    if current_account is None:
                        print("Hệ thống chưa có thông tin tài khoản")
                        print(
                            "Vui lòng mở tài khoản ở Chức năng 1 trước."
                        )
                        continue

                    new_name = input("Nhập tên mới: ")

                    old_name = current_account.account_name

                    current_account.account_name = new_name

                    if old_name != current_account.account_name:
                        print(
                            f"Cập nhật thành công. Tên mới: {current_account.account_name}"
                        )

                case 5:
                    print(
                        "\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---"
                    )

                    print(
                        f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND"
                    )

                    try:
                        new_fee = int(
                            input("Nhập phí giao dịch mới: ")
                        )

                        if BankAccount.update_transaction_fee(
                                new_fee):
                            print(
                                f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND"
                            )
                        else:
                            print(
                                f"Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,} VND"
                            )

                    except ValueError:
                        print("Phí giao dịch phải là số!")

                case 6:
                    print(
                        "Cảm ơn bạn đã sử dụng Vietcombank Digibank!"
                    )
                    break

                case _:
                    print("Vui lòng chọn từ 1 đến 6!")

        except ValueError:
            print("Vui lòng nhập số từ 1 đến 6!")


main()