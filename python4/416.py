from datetime import datetime, timedelta

def to_utc(line):
    # разделяем дату-время и таймзону
    date_part, time_part, tz_part = line.split()
    
    dt = datetime.strptime(date_part + " " + time_part, "%Y-%m-%d %H:%M:%S")
    
    sign = 1 if "+" in tz_part else -1
    h, m = map(int, tz_part[4:].split(":"))
    
    offset = timedelta(hours=h, minutes=m)
    
    return dt - sign * offset   # перевод в UTC


start = to_utc(input().strip())
end = to_utc(input().strip())

print(int((end - start).total_seconds()))