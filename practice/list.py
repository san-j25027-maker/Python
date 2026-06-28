#リスト内包表記

#基本　for のみ
base = [i + 10 for i in range(11)]
print(base)

names = ["斎藤","山田","田中"]
base2 = [i + "さん" for i in names]
print(base2)

#条件付き
if_base = [i for i in range(11) if i % 2 == 0]
print(if_base)

foods = ["apple","banana","lemon"]
if_base2 = [i for i in foods if "a" in i]
print(if_base2)

#三項演算子
if_else = ["あ" if i % 2 == 0 else i for i in range(11)]
print(base)
print(if_else)

kanto = ["千葉","栃木","東京","埼玉"]
if_else2 = [i + "都" if i == "東京" else i + "県" for i in kanto]
print(if_else2)