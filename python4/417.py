import math

r = float(input())
x1, y1 = map(float, input().split())
x2, y2 = map(float, input().split())

def inside(x, y):
    return x*x + y*y <= r*r

# вектор от A к B
dx = x2 - x1
dy = y2 - y1

# коэффициенты для решения уравнения пересечения с окружностью
a = dx*dx + dy*dy
b = 2*(x1*dx + y1*dy)
c = x1*x1 + y1*y1 - r*r

d = b*b - 4*a*c  # дискриминант

if d < 0:
    # нет пересечения
    if inside(x1, y1) and inside(x2, y2):
        print(f"{math.hypot(dx, dy):.10f}")
    else:
        print("0.0000000000")
else:
    sqrt_d = math.sqrt(d)
    t1 = (-b - sqrt_d) / (2*a)
    t2 = (-b + sqrt_d) / (2*a)

    t_min = max(0.0, min(t1, t2))
    t_max = min(1.0, max(t1, t2))

    if t_min > t_max:
        if inside(x1, y1) and inside(x2, y2):
            print(f"{math.hypot(dx, dy):.10f}")
        else:
            print("0.0000000000")
    else:
        length = math.hypot(dx, dy) * (t_max - t_min)
        print(f"{length:.10f}")