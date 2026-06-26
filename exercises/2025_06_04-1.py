#戦闘シミュレーション
a = input().split( )
number = int(a[0])
level = int(a[1])

#相手がいる間繰り返す
for index in range(number):
    e_level = int(input())
    #自分の方がレベルが高い場合
    if level > e_level:
        #相手のレベルの半分を自分のレベルに加算
        level = level + int(e_level / 2)
    #自分の方がレベルが低い場合
    if level < e_level:
        #自分のレベルを半分に減らす
        level = int(level / 2)

#最終的なレベルを出力
print(str(level))