#レストランのメニュー
want = input()
number = int(input())
menu = input().split( )
flag = "No"

#メニューをすべて確認して、欲しいものがあるかを確認
for index in range(number):
    #あったら、Yesにする
    if menu[index] in want:
        flag = "Yes"
#結果を出力
print(flag)