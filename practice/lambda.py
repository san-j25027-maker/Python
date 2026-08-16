#ラムダ式　名前を付けるほどではない小さい関数を使うときに有用
#ラムダ式で作った関数オブジェクトを無名関数という

func = lambda x,y : print(f'{x}さんは{y}です')
func('鈴木','学生')
#他の関数と組み合わせて使う

#map関数：繰り返しオブジェクトのすべてに同じ処理をする
names = ['田中','鈴木','佐藤','高橋']
        #namesにすべて「さん」を付けたlistをresultに格納
result = list(map(lambda x: x + 'さん', names))
print(result)

names2 = ['めい','はる','あおい','ゆう']
result = list(map(lambda x,y: x + y + 'さん', names, names2))
print(result)


#filter関数：繰り返しオブジェクトの中から条件に合うものだけを抽出する
numbers = [5,8,10,12,30]
result = list(filter(lambda x: x % 2 == 0, numbers))
print(result)

#リスト内包表記でも同じことができる。
result = [x + 'さん' for x in names]
print(result)