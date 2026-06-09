atm_vault_balance = 50000000
user_account_balance = 10000000


def display_balances():
    print("\n--- SỐ DƯ ---")
    print("Tài khoản:", user_account_balance)
    print("ATM:", atm_vault_balance)


def deposit_money(amount):
    global atm_vault_balance, user_account_balance

    if amount <= 0:
        print("Số tiền không hợp lệ")
        return

    user_account_balance += amount
    atm_vault_balance += amount

    print("Giao dịch thành công!")
    print("Số dư:", user_account_balance)


def check_withdrawal_rules(amount):
    fee = 1100
    total = amount + fee

    if amount <= 0:
        return "INVALID"

    if amount % 50_000 != 0:
        return "NOT_MULTIPLE"

    if total > user_account_balance:
        return "INSUFFICIENT_FUNDS"

    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"

    return "OK"


def execute_withdrawal(amount, total):
    global atm_vault_balance, user_account_balance

    atm_vault_balance -= amount
    user_account_balance -= total

    print("\n--- BIÊN LAI ---")
    print("Rút:", amount)
    print("Phí: 1100")
    print("Còn lại:", user_account_balance)


while True:
    print("""
============= SMART ATM =============
1. Xem số dư
2. Nạp tiền
3. Rút tiền
4. Thoát
=====================================
""")

    choice = input("Chọn: ")

    if choice == "1":
        display_balances()

    elif choice == "2":
        amount = input("Nhập tiền nạp: ")

        if amount.isdigit():
            deposit_money(int(amount))
        else:
            print("Sai dữ liệu")

    elif choice == "3":
        amount = input("Nhập tiền rút: ")

        if not amount.isdigit():
            print("Sai dữ liệu")
            continue

        amount = int(amount)
        result = check_withdrawal_rules(amount)

        if result == "INVALID":
            print("Số tiền không hợp lệ")

        elif result == "NOT_MULTIPLE":
            print("Phải là bội số 50,000")

        elif result == "INSUFFICIENT_FUNDS":
            print("Không đủ tiền tài khoản")

        elif result == "ATM_OUT_OF_CASH":
            print("ATM không đủ tiền")

        elif result == "OK":
            total = amount + 1100
            execute_withdrawal(amount, total)

    elif choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Sai lựa chọn")