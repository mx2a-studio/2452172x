import keyring
import getpass

from constants import (
    BASIC_SERVICE_NAME,
    ADMIN_SERVICE_NAME,
    USER_KEY,
    PASS_KEY,
)


def main():

    # Basic認証用の資格情報
    print("=== Basic認証用の資格情報登録 ===")

    basic_user = input("ID: ")
    basic_password = getpass.getpass("パスワード: ")

    # サイト管理用の資格情報
    print("=== サイト管理用の資格情報登録 ===")

    admin_user = input("ID: ")
    admin_password = getpass.getpass("パスワード: ")

    # 未入力チェック
    if not all([
        basic_user.strip(),
        basic_password,
        admin_user.strip(),
        admin_password,
    ]):
        raise ValueError("未入力の資格情報があります。")

    # Basic認証用の資格情報を保存
    keyring.set_password(
        BASIC_SERVICE_NAME, USER_KEY, basic_user
    )
    keyring.set_password(
        BASIC_SERVICE_NAME, PASS_KEY, basic_password
    )

    # サイト管理用の資格情報を保存
    keyring.set_password(
        ADMIN_SERVICE_NAME, USER_KEY, admin_user
    )
    keyring.set_password(
        ADMIN_SERVICE_NAME, PASS_KEY, admin_password
    )

    print("資格情報を登録しました。")


if __name__ == "__main__":
    main()