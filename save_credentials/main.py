import keyring

SERVICE_NAME = "csv_upload"
EMPLOYEE_KEY = "employee_code"
PASS_KEY = "password"

userid = keyring.get_password(
    SERVICE_NAME, EMPLOYEE_KEY
)

password = keyring.get_password(
    SERVICE_NAME, PASS_KEY
)

if not userid or not password:
    raise RuntimeError(
        "資格情報が登録されていません。"
        "save_credentials.pyを実行してください。"
    )