from datetime import datetime, timedelta

def parse(line):
    date_part, tz_part = line.split()
    
    # дата
    dt = datetime.strptime(date_part, "%Y-%m-%d")
    
    # часовой пояс
    sign = 1 if "+" in tz_part else -1
    h, m = map(int, tz_part[4:].split(":"))
    offset = timedelta(hours=h, minutes=m) * sign
    
    # переводим в UTC
    return dt - offset


# читаем ввод
d1 = parse(input().strip())
d2 = parse(input().strip())

# разница в секундах → переводим в дни
diff_seconds = abs((d1 - d2).total_seconds())
days = int(diff_seconds // 86400)

print(days)