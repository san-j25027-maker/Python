from datetime import date
t = date.today()
print(t)
#t.year .month .day
#曜日　月～日にそれぞれ０～６が対応している。
print(t.weekday())

d = date(2020,12,24)
print(d)


from datetime import time
t = time(12,15,30,0)
#t.hour .minute .second .microsecond



from datetime import datetime
n = datetime.now()
print(n)

n2 = datetime(2021,4,13,12,30)
print(n2)
#時間は設定されていなければ自動で０になる。日付は設定しなければならない。


#計算
d1 = datetime(2021,5,4)
d2 = datetime(2021,5,1)
result = d1-d2
print(result.days)

from datetime import timedelta
result = d1 + timedelta(days=1)
print(result)


#タイムゾーン
from datetime import timezone
JST = timezone(timedelta(hours=+9))
result = datetime(2020,1,1,12,15,30, tzinfo=JST)
print(result)


#祝日の取得
#pip install jpholiday
import jpholiday
from datetime import datetime
result = jpholiday.year_holidays(2021)
print(result)
result = jpholiday.is_holiday(d1)
print(result)
result = jpholiday.is_holiday_name(d1)
print(result)
