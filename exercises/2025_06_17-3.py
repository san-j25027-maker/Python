#バスの時間

li = input().split(" ")
bus = int(li[0])#busの種類数
K = int(li[1])#乗りたい時間
time2 = 0

for i in range(bus):
    #種類数だけ繰り返す
    n = int(input())
    if i == 0:
        #一回目ならそれをtimeに保持
        time = n
    else:
        dif_n = abs(K - n)
        dif_t = abs(K - time)
        if dif_n == dif_t:
            #どちらも同じなら
            time2 = time
            #time2にtimeを保持しておく
        if dif_n <= dif_t:
            #ｎの方が差が小さいなら
            time = n
            #ｎを保持する
        
if time2 != 0:
    #差が同じものがあるなら
    
    #比較して早い方から出力
    if time2 >= time:
        print(time)
        print(time2)
    else:
        print(time2)
        print(time)
else:
    print(time)