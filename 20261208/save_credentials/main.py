import keyring

from constants import (
    BASIC_SERVICE_NAME,
    ADMIN_SERVICE_NAME,
    USER_KEY,
    PASS_KEY,
)

# Basic認証用の資格情報を取得
basic_user = keyring.get_password(
    BASIC_SERVICE_NAME, USER_KEY
)

basic_password = keyring.get_password(
    BASIC_SERVICE_NAME, PASS_KEY
)

# サイト管理用の資格情報を取得
admin_user = keyring.get_password(
    ADMIN_SERVICE_NAME, USER_KEY
)

admin_password = keyring.get_password(
    ADMIN_SERVICE_NAME, PASS_KEY
)

# 資格情報の取得チェック
if not all([
    basic_user,
    basic_password,
    admin_user,
    admin_password,
]):
    raise RuntimeError(
        "資格情報が登録されていません。"
        "save_credentials.pyを実行してください。"
    )