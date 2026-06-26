#ポイント払い

a = input().split( )
value = int(a[1])
zandaka = int(a[0])
point = 0

for index in range(value):
    bus = int(input())
    #busの運賃よりポイントのほうが多い場合、ポイントから払う
    if point >= bus:
        point = point - bus
        print(str(zandaka) + " " + str(point))
    #ポイントでは足りないなら残高を減らし、ポイントをふやす
    else:
        zandaka = zandaka - bus
        point = point + int(bus * 0.1)
        print(str(zandaka) + " " + str(point))