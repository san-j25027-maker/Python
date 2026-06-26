#ボタンを押すゲーム
a = input().split( )
btn_n = int(a[0])
lim = int(a[1])
push_n = int(input())
log = input().split( )
out = 0
score = 0
count = 1

#押した回数繰り返す
for i in range(push_n):
    #巡回してたならi+1から巡回＊ボタンの個数引いた数が正解
    if i+1 > btn_n:
        corect = i + 1 - btn_n * count
        count = int((i+1)/btn_n)
    else:
        corect = i + 1

    if int(log[i]) == (corect):
        #あってたらスコア加算
        score += 1000
    else:
        #違うならアウトカウント
        out += 1
        #制限回数を超えた場合
        if out >= lim:
            #スコアを-1にして終了する
            score = -1
            break

print(score)