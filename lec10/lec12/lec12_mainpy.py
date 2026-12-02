
import random
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.colors import Normalize


coord = []

for i in range(1, 31):
    x = random.randint(1, 30)
    y = random.randint(1, 30)
    coord.append([x, y])


print("Числа от 1 до 30!!!!")

start_x = float(input("Начальный x: "))
start_y = float(input("Начальный y: "))

end_x = float(input("Конечный x: "))
end_y = float(input("Конечный y: "))


def vec_dist(x1, y1, x2, y2):
    x = x2 - x1
    y = y2 - y1
    return (x**2 + y**2)**0.5


class vector:
    def __init__(self, dist, x, y, color):
        self.dist = dist
        self.x = x
        self.y = y
        self.color = color


class point:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color


class taril:
    def __init__(self, length, color):
        self.length = length
        self.color = color


points = []

for x, y in coord:
    points.append(point(x, y, "dodgerblue"))


start = point(start_x, start_y, "green")
end = point(end_x, end_y, "red")


route = [start]
spisok = points.copy()
current = start

while len(spisok) > 0:

    nearest = min(
        spisok,
        key=lambda p: vec_dist(current.x, current.y, p.x, p.y)
    )

    route.append(nearest)
    spisok.remove(nearest)

    current = nearest


route.append(end)


vectors = []

for i in range(len(route) - 1):

    x = route[i + 1].x - route[i].x
    y = route[i + 1].y - route[i].y

    dist = vec_dist(
        route[i].x,
        route[i].y,
        route[i + 1].x,
        route[i + 1].y
    )

    vectors.append(vector(dist, x, y, "YlOrRd"))


total_length = sum(v.dist for v in vectors)

result = taril(total_length, "YlOrRd")


segments = []

for i in range(len(route) - 1):

    segments.append([
        (route[i].x, route[i].y),
        (route[i + 1].x, route[i + 1].y)
    ])


lengths = [v.dist for v in vectors]

fig, ax = plt.subplots(figsize=(11, 8))

line = LineCollection(
    segments,
    cmap=result.color,
    norm=Normalize(min(lengths), max(lengths)), #Normalize() переводит реальные значения длины в диапазон от 0 до 1
    linewidth=2.5
)

line.set_array(lengths)

ax.add_collection(line)


ax.scatter(
    [p.x for p in points],
    [p.y for p in points],
    color="dodgerblue",
    s=65, #размер точек
    label="Случайные точки",
    zorder=3 #порядок отображения (чем больше, тем выше)
)


ax.scatter(
    start.x,
    start.y,
    color=start.color,
    s=200,
    marker="START",
    label="Начало",
    zorder=5
)


ax.scatter(
    end.x,
    end.y,
    color=end.color,
    s=200,
    marker="END",
    label="Конец",
    zorder=5
)


for i in range(1, len(route) - 1):

    ax.annotate(
        str(i),
        (route[i].x, route[i].y),
        xytext=(5, 5), #смещение текста относительно точки (5, 5) означает смещение на 5 пунктов вправо и 5 пунктов вверх
        textcoords="offset points", #смещение измеряется в пунктах графики
        fontsize=8
    )


colorbar = fig.colorbar(
    line,
    ax=ax,
    pad=0.03  #расстояние между графиком и цветовой шкалой
)

colorbar.set_label("Длина отрезка")


all_x = [p.x for p in route]
all_y = [p.y for p in route]

ax.set_xlim(min(all_x) - 2, max(all_x) + 2)
ax.set_ylim(min(all_y) - 2, max(all_y) + 2)

ax.set_title(
    f"Маршрут | Общая длина: {result.length}",
    fontsize=14
)

ax.set_xlabel("Координата X")
ax.set_ylabel("Координата Y")

ax.grid(True, linestyle="--", alpha=0.3)
ax.legend()

ax.set_aspect("equal", adjustable="box")

plt.tight_layout()
plt.show()
