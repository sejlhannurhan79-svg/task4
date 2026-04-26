x1, y1 = map(float, input().split())
x2, y2 = map(float, input().split())

# отражаем B относительно Ox
y2 = -y2

# если y1 == y2 → прямая горизонтальная
if y1 == y2:
    x = (x1 + x2) / 2
else:
    # коэффициент наклона
    k = (y2 - y1) / (x2 - x1)
    
    # уравнение: y = y1 + k(x - x1)
    # подставляем y = 0
    x = x1 - y1 / k

print(f"{x:.10f} 0.0000000000")