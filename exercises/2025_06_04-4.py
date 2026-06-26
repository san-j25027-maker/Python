#じゃんけんの結果
number = int(input())
count = 0
for index in range(number):
    result = input().split( )
    #勝利していたならcountを増やす
    if result[0] == "G" and result[1] == "C":
        count = count + 1 
    if result[0] == "P" and result[1] == "G":
        count = count + 1
    if result[0] == "C" and result[1] == "P":
        count = count + 1
print(count)