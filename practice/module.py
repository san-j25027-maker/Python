#練習.モジュール・パッケージ
#import xxx
#xxx.yyy.zzz.test_function()
#   .でフォルダの中であることを示す
#from xxx.yyy.zzz import text_function
#test_function()
#from xxx.yyy import zzz
#zzz.test_function()
#   上と同義
import os
#osモジュール
current_dir = os.getcwd()
                #作業ディレクトリを取得
result = os.listdir(current_dir)
                #作業ディレクトリをリストで取得する
print(result)

#mathモジュール
import math
#√２を表示s
result = math.sqrt(2)
print(result)

#パッケージインストール
#コマンドプロンプトでpip install パッケージ名
#pip install numpy
import numpy as np
#以降はnpと略して表記
x = np.array([1,2,3])
y = np.array([10,11,12])
#ベクトル同士で加算
print(x+y)
#pip uninstall numpy