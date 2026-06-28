#ファイルの操作
#f = open(ファイルパス、モード)
#モード：r.読み込み、w.書き込み、a.追記、r+.読み書き
#with f = open(ファイルパス、モード) as 変数名(大体f):
#勝手に閉じてくれる書き方
with open('fail.txt', encoding='utf-8') as f:
    s = f.read()
    print(s)

#先頭の二行のみ
with open("fail.txt",encoding="utf-8") as f:
    for _ in range(2):
        s_line = f.readline()
        print(s_line)

#末尾まで
#readlineが空文字を返すことを利用
with open("fail.txt",encoding="utf-8") as f:
    for _ in range(10):
        s_line = f.readline()
        print(s_line)
        if s_line == "":
            print("終了です")
            break

#書き込み
#with open("fail2.txt",'w',encoding="utf-8") as f:
#    f.write("aaa\niii\nuuu")

#追記
#with open("fail2.txt",'a',encoding="utf-8") as f:
#    f.write("\neee\nooo")

#リストのデータの書き込み
sample_list = ["apple","orange","banana"]
#with open("fail3.txt",'w',encoding="utf-8") as f:
#    f.writelines(sample_list)

s = "\n".join(sample_list)
with open("fail3.txt",'w',encoding="utf-8") as f:
    f.writelines(s)