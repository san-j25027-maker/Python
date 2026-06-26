#渋滞の距離
a = input().split( )
number = int(a[0])
traffic = int(a[1])
meter = 0

#車の数だけ繰り返す
for index in range(number - 1):
    distans = input().split()
    esc = (int(distans[0]))

    #車間距離が基準より小さければ
    if esc <= traffic:
        #渋滞として記録
        meter = meter + esc
print(str(meter))