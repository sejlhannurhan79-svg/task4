import math

r = float(input())
x1, y1 = map(float, input().split())
x2, y2 = map(float, input().split())

def dist(x, y):
    return math.hypot(x, y)

# длина прямого пути
direct = math.hypot(x2 - x1, y2 - y1)

# расстояния до центра
OA = dist(x1, y1)
OB = dist(x2, y2)

# если оба лежат вне круга и отрезок не пересекает круг
# проверяем расстояние от центра до отрезка
def segment_hits_circle():
    dx = x2 - x1
    dy = y2 - y1
    t = -(x1*dx + y1*dy) / (dx*dx + dy*dy)
    t = max(0, min(1, t))
    px = x1 + t*dx
    py = y1 + t*dy
    return dist(px, py) < r

if not segment_hits_circle():
    print(f"{direct:.10f}")
else:
    # длины касательных
    ta = math.sqrt(OA*OA - r*r)
    tb = math.sqrt(OB*OB - r*r)

    # угол между OA и OB
    cos_theta = (x1*x2 + y1*y2) / (OA*OB)
    cos_theta = max(-1, min(1, cos_theta))
    theta = math.acos(cos_theta)

    # углы до касательных
    alpha = math.acos(r / OA)
    beta = math.acos(r / OB)

    # центральный угол дуги
    arc_angle = theta - alpha - beta
    arc = r * arc_angle

    print(f"{ta + arc + tb:.10f}")