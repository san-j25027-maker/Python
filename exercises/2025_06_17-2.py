#ログのフィルター

nunber = int(input())
key = input()
flag = 0

for index in range(nunber):
    word = input()
    #ワードの中にキーワードが含まれているなら出力
    if key in word:
        print(word)
        flag = 1
        #出力があるのでNoneと表示しない

#出力がなかったのでNoneと表示
if flag == 0:
    print(None)