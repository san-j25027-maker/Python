#ファイル名の統一
strings = []
strings = input()
count = 0
#文字数回繰り返す
for index in range(len(strings)):
    #その文字が-なら連続回数を増やす
    if (strings[index]) == '-':
        count = count + 1
    #違ったらリセット
    else:
        count = 0

    #連続していなかったらprintする
    #（連続する部分をプリントしない）
    if count < 2:
        print(strings[index], end = "")