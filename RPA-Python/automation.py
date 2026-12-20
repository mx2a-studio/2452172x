import pyautogui
import time
import random

pyautogui.FAILSAFE = True
# 現在のマウス座標を取得
x, y = pyautogui.position()
print(x, y)

# 指定座標にマウスを移動
pyautogui.moveTo(500, 300)

# 指定座標をクリック
# pyautogui.click(500, 300)

# 3秒間待機
# time.sleep(3)

# キーボード入力
# pyautogui.write("Hello World")

# Enterキーを押す
# pyautogui.press("enter")

# x座標
start_x = 3612

# y座標(FX)
#start_y = 382 #ドル円
#start_y = 870 #ユロドル
start_y = 942 #AUDUSD

# y座標(CFD)
#start_y = 382 #日本225
#start_y = 496 #S500
#start_y = 538 #NG100
#start_y = 1000 #天然ガス
#start_y = 1116 #金スポット

# 座標の移動間隔
step_x = 76
step_y = 38 #通常
#step_y = 734 #日本225,金スポット

# 縦横の処理回数
count_x = 12
count_y = 1

for row in range(count_y):
    for col in range(count_x):

        x = start_x + col * step_x
        y = start_y + row * step_y

        print(f"X={x}, Y={y}")
        pyautogui.click(x, y)
        num = random.randint(0, 10)
        numx = random.randint(100, 2000)
        numy = random.randint(100, 1000)
        pyautogui.moveTo(numx, numy)
        time.sleep(5)
        time.sleep(num)