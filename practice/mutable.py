#イミュータブル：値を変えることができないオブジェクト
#例: int, float, bool, str, tuple
x = 10
print(id(x))
x = x + 5
print(id(x))
#値を変更するたびに新しいオブジェクトを生成

#ミュータブル：値を変えることができるオブジェクト
#例: list, dict, set
x = [1,2,3]
print(id(x))
x.append(4)
print(id(x))

#注意点
y = x
y.append(5)
print(x)
print(y)
#参照を代入しているので、yを変更するとxも変更される

#関数の場合
def func(t):
    t = t + 999
    return t

x = 1
y = func(x)
print(str(x) + "," + str(y))

def func2(t):
    t.append(999)
    return t

x = [1,2,3]
y = func2(x)
print(str(x) + "," + str(y))