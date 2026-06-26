#降水量の計測
number = int(input())
deep = input().split( )
sum = 0

for i in range(number):
    #合計を記録
    sum = sum + int(deep[i])
#平均を計算
average = sum / number

#平均が整数でないのなら切り上げて出力
if average != int(sum / number):
    print(str(int(sum / number) + 1))
else:
    print(str(int(sum / number)))