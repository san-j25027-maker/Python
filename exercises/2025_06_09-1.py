#時差ぼけ

days = int(input())
count = [0] * days
Min = 1000
Max = 0
for index in range(days):
    dayN = input().split( )
    for index1 in range(0,3):
        #到着時間は引き、他は足す
        if index1 == 2:
            count[index] += (24 - int(dayN[2]))
        else:
            count[index] += int(dayN[index1])

    #それぞれ、最大・最小を保持
    if count[index] >= Max:
        Max = count[index]
    if count[index] <= Min:
        Min = count[index]
        
print(str(Min))
print(str(Max))
    