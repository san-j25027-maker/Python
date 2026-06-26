#プレゼント応募規格の実施
a = input().split()
person = int(a[0])
key_A = int(a[1])
key_B = int(a[2])
#応募人数分繰り返す
for i in range(1,person + 1):
    #両方の倍数番目ならABに当選とプリント
    if (i % key_A == 0) & (i % key_B == 0):
        print("AB")
    #Aだけなら”A”
    elif i % key_A == 0:
        print("A")
    #Bだけなら”B"
    elif i % key_B == 0:
        print("B")
    #どちらでもないならNとプリント
    else:
        print("N")