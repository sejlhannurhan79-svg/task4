import json
import re

data = json.loads(input())
q = int(input())

for _ in range(q):
    query = input().strip()
    cur = data
    ok = True

    # разбиваем путь: user.friends[2].name → ['user', 'friends', '[2]', 'name']
    parts = re.findall(r'[a-zA-Z_]\w*|\[\d+\]', query)

    for part in parts:
        if part.startswith('['):  # индекс массива
            index = int(part[1:-1])
            if isinstance(cur, list) and 0 <= index < len(cur):
                cur = cur[index]
            else:
                ok = False
                break
        else:  # ключ объекта
            if isinstance(cur, dict) and part in cur:
                cur = cur[part]
            else:
                ok = False
                break

    if ok:
        print(json.dumps(cur, separators=(',', ':')))
    else:
        print("NOT_FOUND")