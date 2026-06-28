#集合とタプル
#集合
set1 = {1,2,4,2,5}
print(set1)

#リストから変換
li = [1,2,4,2,6]
set2 = set(li)
print(set2)

#実用
result = set1 & set2
result2 = set1 | set2
print(result)
print(result2)

#タプル
tuple1 = (1,3,5,2)
tuple2 = tuple(li)

result3 = tuple1[2]
print(result3)

#タプルの結合
result4 = tuple1 + tuple2
print(result4)

#関数の利用
def test_func():
    x = 2*2
    y = 3*3
    return x,y
#値のみ
result5,result6 = test_func()
print(result5,result6)
#タプルになる
result7 = test_func()
print(result7)