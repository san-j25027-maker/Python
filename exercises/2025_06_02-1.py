#枠で囲む
word = input()
word_number = len(word)

#上の行を表示
#文字数＋１回繰り返す
for index in range(word_number + 1):
    #飾り文字を連続で表示
    print("+", end = "")
#表示の後改行
print("+")

#中央の行を表示
print("+" + word + "+")

#下の行を表示
for index in range(word_number + 2):
    print("+", end = "")