from logging import getLogger,StreamHandler,DEBUG

#ログの出力を命令するオブジェクト：命令
logger = getLogger(__name__)
#                   モジュール名

#どうやって出力するか操作するオブジェクト：実行
handler = StreamHandler()
#       Pythonの標準出力

#ログのレベルの設定
handler.setLevel(DEBUG)
logger.setLevel(DEBUG)
#DEBUG:プログラム内の情報を出力  debug()等それぞれ対応するメソッドがある
#INFO:正常な動きの情報
#WARNING：警告
#ERROR：問題
#CRITICAL：致命的な問題
#logger.error("XXX")　←　loggerはERROR以上を扱う。　logger.debug("XXXX")は出力されない。

#使うハンドラーを設定
logger.addHandler(handler)

#ログの出力
logger.debug('これはデバッグログです。')


#ログのフォーマット
from logging import Formatter,FileHandler
#formatter = logging.Formatter('XXXX')
#XXXXでフォーマットを指定
#ログのレベル：'%(levelname)s'
# モジュール名：'%(name)s'
# メッセージ：'%(message)s'
# 時間：'%(asctime)s'
#ファイル名：'%(filename)s'

#エラーレベル、時間、メッセージ、ファイル名を出力するフォーマットを指定
formatter = Formatter('[%(levelname)s] %(asctime)s - %(message)s (%(filename)s)')

logger = getLogger(__name__)
#handler = StreamHandler()
handler = FileHandler('log.txt')
handler.setLevel(DEBUG)
handler.setFormatter(formatter)
logger.setLevel(DEBUG)
logger.addHandler(handler)

logger.debug("入力値は1000です")
logger.error("ファイルが存在していません。")