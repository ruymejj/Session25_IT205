class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []


    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, new_password):
        if len(new_password) < 6:
            raise ValueError("Password is too short")

        self.__password = new_password


    @property
    def plan(self):
        return self.__plan


    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email


    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit


    def add_profile(self, profile_name):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return

        self.profiles.append(profile_name)
        print(f"Đã thêm Profile: {profile_name}")

    def upgrade_plan(self, new_plan):
        valid_plans = ["Basic", "Standard", "Premium"]

        if new_plan not in valid_plans:
            print("Gói cước không hợp lệ!")
            return

        self.__plan = new_plan
        print(f"Nâng cấp gói thành công: {new_plan}")

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Nền tảng: {NetflixAccount.platform_name}")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước: {self.plan}")

        if len(self.profiles) == 0:
            print("Danh sách Profile: Chưa có")
        else:
            print("Danh sách Profile:")
            for index, profile in enumerate(self.profiles, start=1):
                print(f"{index}. {profile}")

        print(f"Giới hạn Profile hiện tại: {NetflixAccount.max_profiles}")


def main():
    current_account = None

    while True:
        try:
            choice = int(input("""
===== NETFLIX ACCOUNT MANAGER =====
1. Đăng ký tài khoản mới
2. Xem thông tin tài khoản
3. Thêm người xem
4. Nâng cấp gói cước
5. Cập nhật chính sách Netflix
6. Thoát chương trình
===================================
Chọn chức năng (1-6): """))

            match choice:

                case 1:
                    print("\n--- ĐĂNG KÝ TÀI KHOẢN MỚI ---")

                    while True:
                        email = input("Nhập Email: ").strip()

                        if not NetflixAccount.validate_email(email):
                            print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                            continue

                        account = NetflixAccount(email)

                        try:
                            password = input("Nhập mật khẩu: ")
                            account.password = password

                            current_account = account

                            print("Đăng ký tài khoản thành công!")
                            print(f"Email: {email}")
                            print("Gói mặc định: Basic")
                            break

                        except ValueError as e:
                            print(e)

                case 2:
                    if current_account is None:
                        print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                    else:
                        current_account.display_info()

                case 3:
                    if current_account is None:
                        print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                        continue

                    print("\n--- THÊM NGƯỜI XEM ---")

                    profile_name = input("Nhập tên Profile: ").strip()

                    if profile_name == "":
                        print("Tên Profile không được để trống")
                    else:
                        current_account.add_profile(profile_name)

                case 4:
                    if current_account is None:
                        print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                        continue

                    print("\n--- NÂNG CẤP GÓI CƯỚC ---")
                    print("1. Basic")
                    print("2. Standard")
                    print("3. Premium")

                    plan_choice = input("Chọn gói mới: ").strip()

                    match plan_choice:
                        case "1":
                            current_account.upgrade_plan("Basic")
                        case "2":
                            current_account.upgrade_plan("Standard")
                        case "3":
                            current_account.upgrade_plan("Premium")
                        case _:
                            print("Lựa chọn không hợp lệ!")

                case 5:
                    print("\n--- CẬP NHẬT CHÍNH SÁCH NETFLIX ---")
                    print(
                        f"Giới hạn hiện tại: {NetflixAccount.max_profiles}"
                    )

                    try:
                        new_limit = int(
                            input("Nhập số lượng Profile tối đa mới: ")
                        )

                        if new_limit <= 0:
                            print("Giới hạn phải lớn hơn 0")
                        else:
                            NetflixAccount.update_max_profiles(
                                new_limit
                            )

                            print(
                                f"Đã cập nhật giới hạn Profile toàn hệ thống thành {new_limit}"
                            )

                    except ValueError:
                        print("Vui lòng nhập số nguyên!")

                case 6:
                    print(
                        "Cảm ơn bạn đã sử dụng Netflix Account Manager!"
                    )
                    break

                case _:
                    print("Lựa chọn không hợp lệ!")

        except ValueError:
            print("Vui lòng nhập số nguyên từ 1-6!")


main()