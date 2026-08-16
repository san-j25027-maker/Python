x = 1
y = 0

#例外が発生する可能性のある処理
try:
    result = x / y
#例外型と同じ例外発生時の処理
except ZeroDivisionError as e:
    print("ゼロで割ることはできません")
    print(e)
except NameError as e:
    print("変数が定義されていません")
    print(e)
else:
    print(result)
    print("正常に処理が完了しました")
# 最後に必ず実行される。
finally:
    print("処理を終了します")
