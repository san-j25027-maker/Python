#虹が見える日
number = int(input())
days = input().split( )
flag = 0
rainbow = []
for index in range(number):
    weather = int(days[index])
    #前日が雨で今回は晴れなら
    if flag == 1 and weather == 0:
        #虹が見れる可能性があるとして記録
        rainbow.append(str(index))

    #今日の天気が雨ならフラグを立てる
    if weather == 2:
        flag = 1
    else:
        flag = 0

#虹が見れる日があったらそれを出力、なかったらー１
if len(rainbow) == 0:
    print(str(-1))
else:
    #お題、半角スペース区切りのための処理
    esc = ' '.join(rainbow)
    print(esc)