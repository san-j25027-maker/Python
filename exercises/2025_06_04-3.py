#メールのフィルタリング
key = input()
number = int(input())
#メールの件数繰り返す
for index in range(number):
    word = input()
    #キーワードが含まれているか確認
    if key in word:
        print("Yes")
        #含まれていたらYesと出力
    else:
        print("No")
        #なかったらNoと出力