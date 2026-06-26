#ちょうどの支払い

value = int(input())
count = 0
#大きい方から硬貨の数を数える
c_500 = int(value / 500)
c_100 = int((value - c_500 * 500) / 100)
c_50 = int((value - c_500 * 500 - c_100 * 100) / 50)
c_10 = int((value - c_500 * 500 - c_100 * 100 - c_50 * 50) / 10)
c_5 = int((value - c_500 * 500 - c_100 * 100 - c_50 * 50 - c_10 * 10) / 5)
c_1 = int((value - c_500 * 500 - c_100 * 100 - c_50 * 50 - c_10 * 10 - c_5 * 5))

#種類を区別せず、数だけ数える
for index1 in range(c_500):
    count = count + 1
for index2 in range(c_100):
    count = count + 1
for index3 in range(c_50):
    count = count + 1
for index4 in range(c_10):
    count = count + 1
for index5 in range(c_5):
    count = count + 1
for index in range(c_1):
    count = count + 1
print(str(count))
