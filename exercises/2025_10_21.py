#勤怠管理

from datetime import datetime, timedelta

N = int(input())
total_time = timedelta()

for _ in range(N):
    a, b = input().split()
    c = datetime.strptime(a, "%H:%M")
    d = datetime.strptime(b, "%H:%M")
    stay_duration = d - c
    total_time += stay_duration

total_minutes = total_time.total_seconds() // 60
hours = int(total_minutes // 60)
minutes = int(total_minutes % 60)

print(f"{hours} {minutes}")