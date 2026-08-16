#tqdm：ループがどれくらいかかるか、進捗を見れる
from tqdm import tqdm

#for _x in tqdm(range(10**9)):
    #0~999,999,999の範囲でループ
 #   pass


#zip
sales_2020 = [400239,560213,542490,999999]
sales_2019 = [450000,600000,580000]

for current, previous in zip(sales_2020, sales_2019):
    result = (current / previous - 1) * 100
    print(f'{result:.1f}%')
    #999999は2019年のデータがないので、zipでループする際に無視される
    print(current, previous)


#enumerate
names = ['田中', '鈴木', '佐藤', '高橋']
#start=1で1からカウントするように設定
for i, n in enumerate(names,start=1):
    print(f'{i}番目:{n}')