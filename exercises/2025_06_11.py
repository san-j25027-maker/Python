#レストランの人気メニュー
a = input().split( )
number = int(a[0])
lim = int(a[1])
calorie, count = 0, 0

#注文品数繰り返す
for index in range(number):
    menu = input().split( )

    #カロリーを加算
    calorie += int(menu[1])
    #合計カロリーが上限を超えてたら
    if calorie >= lim:
        #ループ終了
        break

        #人気順位トップ１０のものならカウント
    if int(menu[0]) <= 10:
        count += 1

#結果出力
if count == 10:
    print("Yes")
else:
    print(str(count))