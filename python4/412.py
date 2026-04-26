import json

def diff(a, b, path=""):
    res = []
    keys = set(a) | set(b)

    for k in keys:
        p = path + "." + k if path else k

        if k not in a:
            res.append(f"{p} : <missing> -> {json.dumps(b[k], separators=(',', ':'))}")

        elif k not in b:
            res.append(f"{p} : {json.dumps(a[k], separators=(',', ':'))} -> <missing>")

        elif isinstance(a[k], dict) and isinstance(b[k], dict):
            res += diff(a[k], b[k], p)

        elif a[k] != b[k]:
            res.append(f"{p} : {json.dumps(a[k], separators=(',', ':'))} -> {json.dumps(b[k], separators=(',', ':'))}")

    return res


a = json.loads(input())
b = json.loads(input())

ans = diff(a, b)

if not ans:
    print("No differences")
else:
    for line in sorted(ans):
        print(line)