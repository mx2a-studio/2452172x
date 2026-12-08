import keyring
import getpass

SERVICE_NAME = "csv_upload"
EMPLOYEE_KEY = "employee_code"
PASS_KEY = "password"


def main():
    userid = input("社員コードを入力してください: ")
    password = getpass.getpass(
        "パスワードを入力してください: "
    )

    if not userid.strip() or not password:
        raise ValueError("資格情報が入力されていません。")

    keyring.set_password(
        SERVICE_NAME, EMPLOYEE_KEY, userid
    )

    keyring.set_password(
        SERVICE_NAME, PASS_KEY, password
    )

    print("資格情報を登録しました。")


if __name__ == "__main__":
    main()