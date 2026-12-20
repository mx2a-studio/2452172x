import pyautogui
import time

print("マウス座標取得ツール")
print("Ctrl+Cで終了\n")

try:
    while True:
        x, y = pyautogui.position()
        print(f"X: {x:6}  Y: {y:6}", end="\r", flush=True)
        time.sleep(0.1)

except KeyboardInterrupt:
    print("\n終了しました")
